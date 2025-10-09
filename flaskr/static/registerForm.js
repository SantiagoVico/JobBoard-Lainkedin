const signInButton = document.getElementById("signIn");
const signUpButton = document.getElementById("signUp");
const hideInSignInElements = document.querySelectorAll(".hideInSignIn");
const passwordsInputs = document.querySelectorAll(".passwordInput");
const validationButtons = document.querySelectorAll(".learn-more-btn");

var b_Is_SignInMode;
signUpButton.classList.add("selectedButton");
validationButtons[0].style.display="none";

//#region hide/display
function selectedButton(b_isSignInMode) {
    if (b_isSignInMode) {
        signInButton.classList.add("selectedButton");
        signUpButton.classList.remove("selectedButton");

        b_Is_SignInMode = true;

        validationButtons[0].style.display="block";
        validationButtons[1].style.display="none";

        hideInSignInElements.forEach((e) => {
            e.style.display = "none";
        });
    } else {

        signUpButton.classList.add("selectedButton");
        signInButton.classList.remove("selectedButton");

        b_Is_SignInMode = false;


        validationButtons[0].style.display="none";
        validationButtons[1].style.display="block";

        hideInSignInElements.forEach((e) => {
            e.style.display = "block";
        });
    }
}
signInButton.addEventListener("click",()=>selectedButton(true))
signUpButton.addEventListener("click",()=>selectedButton(false))

