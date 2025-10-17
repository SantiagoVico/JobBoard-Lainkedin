// Sidebar button functionality
const buttonPosts = document.querySelector(".postsBtn")
const buttonTags = document.querySelector(".tagsBtn")
const buttonUser = document.querySelector(".usersBtn")

const managePost = document.querySelector(".ManagePost");
const manageTags = document.querySelector(".ManageTags");
const manageUsers = document.querySelector(".ManageUsers");

const sidebar = document.querySelector('.sidebar');
const sidebarToggle = document.getElementById('sidebar-toggle');

buttonPosts.addEventListener("click", ()=>hideAndDisplaySubmenu("Manage"));
buttonTags.addEventListener("click", ()=>hideAndDisplaySubmenu("Posts"));
buttonUser.addEventListener("click", ()=>hideAndDisplaySubmenu("Profile"));

var isLogoutclosePanelOpen = true;
var isSidebarOpen = true;
hideAndDisplaySubmenu("Manage");

function hideAndDisplaySubmenu(submenuName){
    collapseAllMenus();
    displaySubmenu(submenuName);
}
function displaySubmenu(submenuName){
    switch(submenuName){
        case "Manage":
            buttonPosts.style.backgroundColor = "#8CB3DB";
            managePost.classList.remove("collapsed");
            break;
        case "Posts":
            buttonTags.style.backgroundColor = "#8CB3DB";
            manageTags.classList.remove("collapsed");
            break;
        case "Profile":
            buttonUser.style.backgroundColor = "#8CB3DB";
            manageUsers.classList.remove("collapsed");
            break;
    }
}
function collapseAllMenus(){
    managePost.classList.add("collapsed");
    manageTags.classList.add("collapsed");
    manageUsers.classList.add("collapsed");
    
    buttonPosts.style.backgroundColor = "#B9936CD9";
    buttonTags.style.backgroundColor = "#B9936CD9";
    buttonUser.style.backgroundColor = "#B9936CD9";

}

document.querySelector(".editProfile").style.display = "none";
document.querySelector(".mySpaceButton").addEventListener("click", ()=>toggleProfile());
document.querySelector(".closePanel").addEventListener("click", ()=>toggleProfile());

function toggleProfile(){
    isLogoutclosePanelOpen = !isLogoutclosePanelOpen;
    if(isLogoutclosePanelOpen)
    {
        document.querySelector(".editProfile").style.display = "none";
    }
    else
    {
        document.querySelector(".editProfile").style.display = "flex";
    }
}
// Sidebar toggle functionality
sidebarToggle.addEventListener('click', () => {
    isSidebarOpen = !isSidebarOpen;
    sidebar.classList.toggle('collapsed');
    sidebarToggle.textContent = isSidebarOpen ? '>' : '<';
});