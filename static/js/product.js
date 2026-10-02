console.log("%c product.js loaded", "color: blue");


$(function(){

  $(".product-collection").on("change", ()=>{
    const selectedValue=$(".product-collection").val();
    if(selectedValue === "DRINK"){
      $("#product-size").hide();
      $("#product-value").show();
    } else{
      $("#product-size").show();
      $("#product-value").hide();
    }
  });

  $("#process-btn").on("click", ()=>{
      $(".dish-container").slideToggle(500);
      $("#process-btn").css("display", "none");
  });

  $("#cancel-button").on("click", ()=>{
      $(".dish-container").slideToggle(100);
      $("#process-btn").css("display", "flex");
  });

  $(".new-product-status").on("change", async function(e) {
    try{
    
      const targetId=e.target.id;
      const newStatus=$(`#${targetId}.new-product-status`).val();

      const response=await axios.post("/admin/product/edit", {
        id: targetId,
        product_status: newStatus,
      });

      console.log("axiosResponse", response);
      const {status, result}=response.data;
      console.log("update-chosen-product:", result);

      $(".new-product-status").blur();
    } catch(err){
      console.log("update-chosen-product, Error:", err);
    }
  });
});


function validateForm(){
    const productName=$(".product-name").val();
    const productPrice=$(".product-price").val();
    const productLeftCount=$(".product-left-count").val();
    const productCollection=$(".product-collection").val();
    const productDesc=$(".product-desc").val();
    const productStatus=$(".product-status").val();

    const isNotValid=
      productName === "" ||
      productPrice === "" || 
      productLeftCount === "" || 
      productCollection === "" ||
      productDesc === "" ||
      productStatus === "" ;

    if(isNotValid){
      alert("Please insert all details!");
      return false;
    }

    return true;
}

function previewFileHandler(input, order){
   console.log("input", input);
   const imgaeClassName= input.className;

   const file=$(`.${imgaeClassName}`).get(0)?.files[0];
   const validImageTypes=["image/jpg", "image/jpeg", "image/png"];
   const isValid=validImageTypes.includes(file?.type);

   if(isValid){
    alert("Please insert only jpeg, jpg and png files");
   }
   if(file){
    const reader=new FileReader();
    reader.onload= function(){
        $(`#image-section-${order}`).attr("src", reader.result);
    };
    reader.readAsDataURL(file);
    }
}