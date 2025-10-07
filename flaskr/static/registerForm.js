const signInButton = document.getElementById("signIn");
const signUpButton = document.getElementById("signUp");
const hideInSignInElements = document.querySelectorAll(".hideInSignIn");
const passwordsInputs = document.querySelectorAll(".passwordInput");

var b_Is_SignInMode;
signUpButton.classList.add("selectedButton");

//#region hide/display
function selectedButton(b_isSignInMode) {
    if (b_isSignInMode) {
        signInButton.classList.add("selectedButton");
        signUpButton.classList.remove("selectedButton");

        b_Is_SignInMode = true;

        hideInSignInElements.forEach((e) => {
            e.style.display = "none";
        });
    } else {

        signUpButton.classList.add("selectedButton");
        signInButton.classList.remove("selectedButton");

        hideInSignInElements.forEach((e) => {
            e.style.display = "block";
        });
        b_Is_SignInMode = false;
    }
}
signInButton.addEventListener("click", () => selectedButton(true))
signUpButton.addEventListener("click", () => selectedButton(false))
    //#endregion hide/display
    //#region passwords
document.getElementById("SignUpInButton").addEventListener("click", () => passwordsMatch());

function passwordsMatch() {
    if (passwordsInputs[0].value == passwordsInputs[1].value && passwordsInputs[1].value != "") {
        window.alert("Passwords match");
        return true;
    } else {
        window.alert("Passwords dont match or empty");
        return false;
    }
}
//#endregion passwords