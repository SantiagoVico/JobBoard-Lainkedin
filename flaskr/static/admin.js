// Sidebar button functionality
const buttonPosts = document.querySelector(".postsBtn")
const buttonTags = document.querySelector(".tagsBtn")
const buttonUser = document.querySelector(".usersBtn")

const managePost = document.querySelector(".ManagePost");
const manageTags = document.querySelector(".ManageTags");
const manageUsers = document.querySelector(".ManageUsers");

buttonPosts.addEventListener("click", ()=>hideAndDisplaySubmenu("Manage"));
buttonTags.addEventListener("click", ()=>hideAndDisplaySubmenu("Posts"));
buttonUser.addEventListener("click", ()=>hideAndDisplaySubmenu("Profile"));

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
