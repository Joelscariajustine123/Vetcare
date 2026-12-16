from datetime import date, time

from django.test import TestCase
from django.urls import reverse

from accounts.models import User
from doctor.models import Appointment
from pet_owner.models import Pet


class RoleAccessTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_user('admin1', password='pw-admin-123', role='admin')
        self.doctor = User.objects.create_user('doc1', password='pw-doc-123', role='doctor', head=self.admin)
        self.owner = User.objects.create_user('owner1', password='pw-owner-123', role='pet_owner', head=self.doctor)
        self.other_owner = User.objects.create_user('owner2', password='pw-owner-456', role='pet_owner', head=self.doctor)
        self.pet = Pet.objects.create(owner=self.owner, name='Rex', species='Dog')
        self.other_pet = Pet.objects.create(owner=self.other_owner, name='Tom', species='Cat')

    def login(self, username, password):
        return self.client.post(reverse('accounts:login'), {'Username': username, 'Password': password})

    def test_login_redirects_by_role(self):
        self.assertRedirects(self.login('admin1', 'pw-admin-123'), reverse('adminapp:home'))
        self.client.logout()
        self.assertRedirects(self.login('doc1', 'pw-doc-123'), reverse('doctor:dashboard'))
        self.client.logout()
        self.assertRedirects(self.login('owner1', 'pw-owner-123'), reverse('pet_owner:home'))

    def test_invalid_login_shows_error(self):
        response = self.login('owner1', 'wrong')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Invalid credentials')

    def test_login_without_fields_does_not_crash(self):
        response = self.client.post(reverse('accounts:login'), {})
        self.assertEqual(response.status_code, 200)

    def test_anonymous_user_is_sent_to_login(self):
        response = self.client.get(reverse('doctor:dashboard'))
        self.assertRedirects(response, '/?next=' + reverse('doctor:dashboard'))

    def test_wrong_role_gets_403(self):
        self.login('owner1', 'pw-owner-123')
        self.assertEqual(self.client.get(reverse('adminapp:home')).status_code, 403)
        self.assertEqual(self.client.get(reverse('doctor:dashboard')).status_code, 403)

    def test_admin_cannot_delete_user_outside_their_tree(self):
        outsider = User.objects.create_user('outsider', password='x-pw-12345', role='pet_owner')
        self.login('admin1', 'pw-admin-123')
        self.assertEqual(self.client.get(reverse('adminapp:delete_user', args=[outsider.id])).status_code, 404)
        self.assertTrue(User.objects.filter(id=outsider.id).exists())

    def test_admin_can_delete_user_in_their_tree(self):
        self.login('admin1', 'pw-admin-123')
        self.client.get(reverse('adminapp:delete_user', args=[self.other_owner.id]))
        self.assertFalse(User.objects.filter(id=self.other_owner.id).exists())

    def test_admin_add_doctor_hashes_password(self):
        self.login('admin1', 'pw-admin-123')
        self.client.post(reverse('adminapp:add_doctor'), {
            'username': 'newdoc', 'email': 'd@example.com', 'password': 'pw-new-12345',
        })
        new_doc = User.objects.get(username='newdoc')
        self.assertEqual(new_doc.role, 'doctor')
        self.assertEqual(new_doc.head, self.admin)
        self.assertTrue(new_doc.check_password('pw-new-12345'))

    def test_owner_cannot_book_with_someone_elses_pet(self):
        self.login('owner1', 'pw-owner-123')
        self.assertEqual(self.client.post(reverse('pet_owner:book_appointment'), {
            'pet': self.other_pet.id, 'date': '2026-12-20', 'time': '10:00',
        }).status_code, 404)
        self.assertFalse(Appointment.objects.exists())

    def test_owner_books_with_own_pet_and_doctor(self):
        self.login('owner1', 'pw-owner-123')
        self.client.post(reverse('pet_owner:book_appointment'), {
            'pet': self.pet.id, 'date': '2026-12-20', 'time': '10:00',
        })
        appt = Appointment.objects.get()
        self.assertEqual(appt.doctor, self.doctor)
        self.assertEqual(appt.pet_name, 'Rex')
        self.assertEqual(appt.date, date(2026, 12, 20))
        self.assertEqual(appt.time, time(10, 0))

    def test_doctor_can_only_report_on_own_patients(self):
        self.login('doc1', 'pw-doc-123')
        self.assertEqual(self.client.get(reverse('doctor:add_report', args=[self.pet.id])).status_code, 200)
        other_admin = User.objects.create_user('admin2', password='pw-admin-456', role='admin')
        stranger_doc = User.objects.create_user('doc2', password='pw-doc-456', role='doctor', head=other_admin)
        stranger_pet = Pet.objects.create(owner=User.objects.create_user('o3', password='x-pw-12345', role='pet_owner', head=stranger_doc), name='Max', species='Dog')
        self.assertEqual(self.client.get(reverse('doctor:add_report', args=[stranger_pet.id])).status_code, 404)

    def test_appointments_page_renders(self):
        self.login('doc1', 'pw-doc-123')
        self.assertEqual(self.client.get(reverse('doctor:appointments')).status_code, 200)
