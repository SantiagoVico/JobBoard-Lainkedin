const signInButton = document.getElementById("signIn");
const signUpButton = document.getElementById("signUp");
const hideInSignInElements = document.querySelectorAll(".hideInSignIn");
const passwordsInputs = document.querySelectorAll(".passwordInput");
const validationButtons = document.querySelectorAll(".learn-more-btn");
const companyCheckbox = document.querySelector(".companyCheckbox");
const hideInCompanyElements = document.querySelectorAll(".hideInCompany");
const nameLabel = document.getElementById("nameLabel");
const nameInput = document.getElementById("firstNameInput");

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
        if(companyCheckbox.checked){
            hideInCompanyElements.forEach((e) => {e.style.display="none";});
        }
    }
}
signInButton.addEventListener("click",()=>selectedButton(true))
signUpButton.addEventListener("click",()=>selectedButton(false))

companyCheckbox.addEventListener("click",()=>{
    if(companyCheckbox.checked){
        nameLabel.innerText = "Company Name";
        nameLabel.parentElement.classList.remove("twoBytwoCentered");

        nameLabel.style.display="block";
        nameInput.classList.add("forcedLargeInput");

        hideInCompanyElements.forEach((e) => {e.style.display="none";});
    }else{
        nameLabel.innerText = "First Name";
        nameLabel.parentElement.classList.add("twoBytwoCentered");
        hideInCompanyElements.forEach((e) => {e.style.display="block";});
        nameInput.classList.remove("forcedLargeInput");
    }
})
//#endregion