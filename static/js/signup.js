console.log("%c signup.js loaded", "color: blue");

function previewRestaurantImageHandler(){
    const file= $(".member-image").get(0)?.files[0];
    console.log("files:", file);
    
    const validImageTypes=["image/jpg", "image/jpeg", "image/png"];
    const isValid=validImageTypes.includes(file?.type);
    if(isValid){
        alert("Please insert only jpeg, jpg and png files");
    }

    if(file){
        const reader=new FileReader();
        reader.onload= function(){
            $(".upload-img-frame").attr("src", reader.result);
        };
        reader.readAsDataURL(file);
    }

}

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

    const restaurantImage=$(".member-image").get(0)?.files[0]?.name 
    ? $(".member-image").get(0).files[0].name : null;

    if(!restaurantImage){
        alert("Please insert restaurant image");
        return false;
    }

    return true;
}