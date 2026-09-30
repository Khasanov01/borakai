console.log("%c signup.js loaded", "color: blue");

function ValidateSignupForm(){
   const memberNick=$(".member-nick").val();
    const memberPhone=$(".member-phone").val();
    const memberPassword=$(".member-password").val();
    const confirmPassword=$(".confirm-password").val();

    if (
        memberNick === "" ||
        memberPhone === "" ||
        memberPassword === "" ||
        confirmPassword === ""
    ) {
        alert("Please insert all required inputs!");
        return false;
    }

    if(memberPassword !==confirmPassword){
        alert("Please enter the same password");
        return false;
    }
}