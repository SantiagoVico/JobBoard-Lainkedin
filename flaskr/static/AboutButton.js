const aboutButtons = document.querySelectorAll(".learn-more-btn");
var buttonsStates = new Map();
var isProfileOpen = true;

document.querySelectorAll(".blablaLong").forEach((inel)=>inel.style.display="none");
aboutButtons.forEach((b)=>{
    buttonsStates.set(b,false);
    b.addEventListener("click", ()=>{
        buttonsStates.set(b,!buttonsStates.get(b));
        if(buttonsStates.get(b))
        {
            b.parentElement.classList.add("expanded");
            // Change the inner html property to change the text
            b.parentElement.querySelectorAll(".blablaLong").forEach((inel)=>inel.style.display="block");
            b.innerHTML = "Shrinken";
        }
        else
            {
                b.parentElement.classList.remove("expanded");
                // Change the inner html property to change the text
                //b.parentElement.querySelector(".job-desc").innerHTML = "";
                b.parentElement.querySelectorAll(".blablaLong").forEach((inel)=>inel.style.display="none");
            b.innerHTML = "LearnMore";
        }
    });
});

try{
    document.querySelector(".editProfile").style.display = "none";
    document.querySelector(".mySpaceButton").addEventListener("click", ()=>toggleProfile());
    document.querySelector(".closePanel").addEventListener("click", ()=>toggleProfile());
}
catch{}
function toggleProfile(){
    console.log("toggleProfile");
    isProfileOpen = !isProfileOpen;
    if(isProfileOpen)
    {
        document.querySelector(".editProfile").style.display = "none";
    }
    else
    {
        document.querySelector(".editProfile").style.display = "flex";
    }
}