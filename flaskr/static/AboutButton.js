const aboutButtons = document.querySelectorAll(".learn-more-btn");
var buttonsStates = new Map();

aboutButtons.forEach((b)=>{
    buttonsStates.set(b,false);
    b.addEventListener("click", ()=>{
        buttonsStates.set(b,!buttonsStates.get(b));
        if(buttonsStates.get(b))
        {
            b.parentElement.classList.add("expanded");
            b.parentElement.querySelector(".job-desc").innerHTML = "There should be displayed the "
        }
        else
        {
            b.parentElement.classList.remove("expanded")
            b.parentElement.querySelector(".job-desc").innerHTML = "with database this should display clamped text"
        }
    });
});

