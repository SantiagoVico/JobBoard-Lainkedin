import register_user from app.py;
const registerbutton = document.getElementById("sign up");
let firstnameinput = document.getElementById("first name");
let lastnameinput = document.getElementById("last name");
let emailinput = document.getElementById("email");
let passwordinput = document.getElementById("password");

registerbutton.addEventListener("click", ()=> {
    $.ajax({
	type : "POST",
	url : '/login',
	dataType: "json",
	data: JSON.stringify({"first_name": firstnameinput.value,"last_name": lastnameinput.value,"email": emailinput.value,"password":passwordinput.value }),
	contentType: 'application/json;charset=UTF-8',
	success: register_user (data)
	});
})