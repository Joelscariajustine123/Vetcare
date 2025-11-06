//   <-------------------------   admin ------------------------------------->
function switchPage(page) {
    document.querySelectorAll(".dash-page").forEach(p => p.classList.add("hide"));
    document.getElementById(page).classList.remove("hide");

    document.querySelectorAll(".dash-menu-item").forEach(i => i.classList.remove("dash-menu-active"));
    document.querySelector(`[data-page="${page}"]`).classList.add("dash-menu-active");
}

document.querySelectorAll(".dash-menu-item, .dash-btn[data-page]").forEach(btn => {
    btn.addEventListener("click", () => {
        switchPage(btn.getAttribute("data-page"));
    });
});

//   <-------------------------  end admin ------------------------------------->

//   <-------------------------  Doctor ------------------------------------->
document.addEventListener("DOMContentLoaded", () => {

  function switchPage(page) {
    document.querySelectorAll(".dash-page").forEach(p => p.classList.add("hide"));
    document.getElementById(page).classList.remove("hide");

    document.querySelectorAll(".dash-menu-item").forEach(i => i.classList.remove("dash-menu-active"));
    document.querySelector(`[data-page="${page}"]`).classList.add("dash-menu-active");
  }

  document.querySelectorAll(".dash-menu-item, [data-page]").forEach(btn => {
    btn.addEventListener("click", () => switchPage(btn.getAttribute("data-page")));
  });

});


// <-------------------------  end Doctor ------------------------------------->


// <-------------------------  Pet Owner ------------------------------------->

document.addEventListener("DOMContentLoaded", () => {

  function switchPage(page) {
    document.querySelectorAll(".dash-page").forEach(p => p.classList.add("hide"));
    document.getElementById(page).classList.remove("hide");

    document.querySelectorAll(".dash-menu-item").forEach(i => i.classList.remove("dash-menu-active"));
    const menu = document.querySelector(`[data-page="${page}"]`);
    if (menu) menu.classList.add("dash-menu-active");
  }

  document.querySelectorAll(".dash-menu-item, [data-page]").forEach(btn => {
    btn.addEventListener("click", () => switchPage(btn.getAttribute("data-page")));
  });

});

// <------------------------- End Pet Owner ------------------------------------->