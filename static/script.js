let sessionId = localStorage.getItem("sessionId");

if(!sessionId){
sessionId = Date.now().toString();
localStorage.setItem("sessionId",sessionId);
}

async function sendMessage(){

let input = document.getElementById("userInput");

let message = input.value;

let response = await fetch("/api/chat",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({
sessionId:sessionId,
message:message
})

});

let data = await response.json();

let messages = document.getElementById("messages");

messages.innerHTML += "<p><b>You:</b> "+message+"</p>";
messages.innerHTML += "<p><b>AI:</b> "+data.reply+"</p>";

input.value="";
}