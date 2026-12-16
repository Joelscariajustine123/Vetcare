from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import User

class CustomUserCreationForm(UserCreationForm):
    # Extra dropdown for Pet Owners to choose which Admin they belong to
    admin_head = forms.ModelChoiceField(
        queryset=User.objects.filter(role='admin'),
        required=False,
        label="Select Admin (Only for Pet Owners)"
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'email', 'role', 'admin_head', 'head')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Default empty dropdown
        self.fields['head'].queryset = User.objects.none()

        if 'role' in self.data:
            role = self.data.get('role')

            # ✅ When registering doctor → choose an Admin as head
            if role == 'doctor':
                self.fields['head'].queryset = User.objects.filter(role='admin')

            # ✅ When registering pet owner → choose doctor under selected admin
            elif role == 'pet_owner':
                admin_id = self.data.get('admin_head')  # admin selected first
                if admin_id:
                    self.fields['head'].queryset = User.objects.filter(role='doctor', head_id=admin_id)

            # ✅ Medical store → choose doctor under selected admin
            elif role == 'medical':
                admin_id = self.data.get('admin_head')
                if admin_id:
                    self.fields['head'].queryset = User.objects.filter(role='doctor', head_id=admin_id)


class CustomUserChangeForm(UserChangeForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'role', 'head')
