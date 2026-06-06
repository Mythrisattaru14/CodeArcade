function showHint(){

const box =
document.getElementById("hintBox");

if(box.style.display=="block"){

box.style.display="none";

}else{

box.style.display="block";

}

}

let time=30;

const timer =
document.getElementById("timer");

if(timer){

setInterval(()=>{

time--;

timer.innerText=time;

if(time<=0){

location.reload();

}

},1000);

}