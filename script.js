function validateForm(){

let name = document.getElementById("name").value.trim();
let email = document.getElementById("email").value.trim();
let mobile = document.getElementById("mobile").value.trim();
let department = document.getElementById("department").value;
let feedback = document.getElementById("feedback").value.trim();
let gender = document.querySelector('input[name="gender"]:checked');

let emailPattern = /^[^ ]+@[^ ]+\.[a-z]{2,3}$/;

if(name == ""){
alert("Enter Name");
return false;
}

if(!email.match(emailPattern)){
alert("Enter valid email");
return false;
}

if(!/^[0-9]{10}$/.test(mobile)){
alert("Enter valid 10 digit mobile number");
return false;
}

if(department == ""){
alert("Select Department");
return false;
}

if(!gender){
alert("Select Gender");
return false;
}

if(feedback.split(/\s+/).length < 5){
alert("Feedback must be at least 5 words");
return false;
}

alert("Feedback Submitted Successfully!");
return true;

}