const aboutButtons = document.querySelectorAll(".learn-more-btn");
var buttonsStates = new Map();

aboutButtons.forEach((b)=>{
    buttonsStates.set(b,false);
    b.addEventListener("click", ()=>{
        buttonsStates.set(b,!buttonsStates.get(b));
        if(buttonsStates.get(b))
        {
            b.parentElement.classList.add("expanded");
            // Change the inner html property to change the text
            //b.parentElement.querySelector(".job-desc").innerHTML = "";
            b.innerHTML = "Shrinken";
        }
        else
        {
            b.parentElement.classList.remove("expanded");
            // Change the inner html property to change the text
            //b.parentElement.querySelector(".job-desc").innerHTML = "";
            b.innerHTML = "LearnMore";
        }
    });
});
