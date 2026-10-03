console.log("%c users.js loaded", "color: blue");

$(function() {
  $(".member-status").on("change", function(e){
   const memberId=e.target.id;
   newStatus=$(`#${memberId}.member-status`).val();

   axios.post("/admin/user/edit", {
    id: memberId,
    member_status: newStatus,
   })
   .then(response=> {
     console.log("axiosResponse", response);
     const {status, result}=response.data;
     console.log("update-chosen-user:", result);

     $(".member-status").blur();
   })
   .catch(err=> {
    console.log("update-chosen-user, Error:", err);
   });
  });
});