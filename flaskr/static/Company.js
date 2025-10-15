// Sidebar variables
const sidebar = document.querySelector('.sidebar');
//const sidebarBtn = sidebar.querySelectorAll('button');
const sidebarToggle = document.getElementById('sidebar-toggle');

var isSidebarOpen = true;
var isLogoutOpen = true;

// Sidebar toggle functionality
sidebarToggle.addEventListener('click', () => {
    isSidebarOpen = !isSidebarOpen;
    sidebar.classList.toggle('collapsed');
    sidebarToggle.textContent = isSidebarOpen ? '>' : '<';
});

// Sidebar button functionality
const buttonApp = document.querySelector(".manageBtn")
const buttonPost = document.querySelector(".postsBtn")
const buttonProfile = document.querySelector(".reportsBtn")

const manageSubmenu = document.querySelector(".ManagePost");
const postSubmenu = document.querySelector(".PostApplication");
const profileSubmenu = document.querySelector(".Profile");

buttonApp.addEventListener("click", ()=>hideAndDisplaySubmenu("Manage"));
buttonPost.addEventListener("click", ()=>hideAndDisplaySubmenu("Posts"));
buttonProfile.addEventListener("click", ()=>hideAndDisplaySubmenu("Profile"));

hideAndDisplaySubmenu("Manage");

function hideAndDisplaySubmenu(submenuName){
    collapseAllMenus();
    displaySubmenu(submenuName);
}
function displaySubmenu(submenuName){
    switch(submenuName){
        case "Manage":
            buttonApp.style.backgroundColor = "#8CB3DB";
            manageSubmenu.classList.remove("collapsed");
            break;
        case "Posts":
            buttonPost.style.backgroundColor = "#8CB3DB";
            postSubmenu.classList.remove("collapsed");
            break;
        case "Profile":
            buttonProfile.style.backgroundColor = "#8CB3DB";
            profileSubmenu.classList.remove("collapsed");
            break;
    }
}
function collapseAllMenus(){
    manageSubmenu.classList.add("collapsed");
    postSubmenu.classList.add("collapsed");
    profileSubmenu.classList.add("collapsed");
    
    buttonApp.style.backgroundColor = "#B9936CD9";
    buttonPost.style.backgroundColor = "#B9936CD9";
    buttonProfile.style.backgroundColor = "#B9936CD9";

}

document.querySelector(".editProfile").style.display = "none";
document.querySelector(".mySpaceButton").addEventListener("click", ()=>toggleProfile());
document.querySelector(".closePanel").addEventListener("click", ()=>toggleProfile());

function toggleProfile(){
    isLogoutOpen = !isLogoutOpen;
    if(isLogoutOpen)
    {
        document.querySelector(".editProfile").style.display = "none";
    }
    else
    {
        document.querySelector(".editProfile").style.display = "flex";
    }
}