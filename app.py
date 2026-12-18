from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = r"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Christmas Letters India</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#101a15;color:white;font-family:Arial}
header{text-align:center;padding:28px 10px;background:#07502e}
header h1{font-size:26px}
main{max-width:700px;margin:auto;padding:15px}
h2{color:#f2d58c}
.panel{background:#1d2b23;padding:17px;border-radius:15px;margin:16px 0}
.templates{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}
.choice{border:2px solid #526356;border-radius:12px;padding:8px;background:#17221c;color:white;text-align:center}
.choice.selected{border:3px solid #edcf79}
.sample{height:115px;border-radius:8px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:22px;font-weight:bold;padding:8px}
input,textarea{width:100%;padding:13px;margin:7px 0 13px;border-radius:9px;border:1px solid #64766a;background:#101a15;color:white;font-size:16px}
textarea{min-height:130px}
label{color:#f1d68e}
button{padding:13px;border:0;border-radius:9px;font-weight:bold;cursor:pointer}
.action{width:100%;margin-top:10px;background:#16864d;color:white;font-size:16px}
.gold{background:#e4c77b;color:#172019}
#card{height:430px;border:6px double #e5c879;border-radius:15px;padding:25px 20px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;white-space:pre-wrap;overflow:hidden;position:relative}
#card h2{font-size:29px;color:inherit}
#cardText{font-family:Georgia,serif;font-size:17px;line-height:1.7;max-width:100%;overflow-wrap:anywhere}
#cardFrom{margin-top:20px;font-weight:bold}
.green{background:linear-gradient(140deg,#07552f,#10251a);color:#fff5dc}
.red{background:linear-gradient(140deg,#9d1429,#3d0916);color:#fff0d0}
.blue{background:linear-gradient(140deg,#153d75,#07172e);color:white}
.pink{background:linear-gradient(140deg,#a33e72,#481d50);color:#fff2f7}
.white{background:linear-gradient(140deg,#f9f7ed,#cbd4dc);color:#23394b}
.santa{background:linear-gradient(140deg,#c52b26,#69131b);color:white}
.snow{position:fixed;top:-20px;color:white;pointer-events:none;z-index:9;animation:fall linear infinite}
@keyframes fall{to{transform:translateY(110vh) rotate(360deg)}}
footer{text-align:center;color:#aaa;padding:25px}
</style>
</head>
<body>
<header>
<div style="font-size:40px">🎄</div>
<h1>CHRISTMAS LETTERS INDIA</h1>
<p>Make Your Own Christmas Greeting Card ❤️</p>
</header>
<main>
<div class="panel">
<h2>🎁 1. Select Your Card</h2>
<div class="templates">
<button class="choice selected" onclick="choose('green',this)">
<div class="sample green">🎄<br>Royal Christmas</div>Card 1
</button>
<button class="choice" onclick="choose('red',this)">
<div class="sample red">✨<br>Red & Gold</div>Card 2
</button>
<button class="choice" onclick="choose('blue',this)">
<div class="sample blue">❄️<br>Snow Winter</div>Card 3
</button>
<button class="choice" onclick="choose('santa',this)">
<div class="sample santa">🎅<br>Santa Special</div>Card 4
</button>
<button class="choice" onclick="choose('pink',this)">
<div class="sample pink">❤️<br>Love Christmas</div>Card 5
</button>
<button class="choice" onclick="choose('white',this)">
<div class="sample white">⭐<br>White Luxury</div>Card 6
</button>
</div>
</div>

<div class="panel">
<h2>✍️ 2. Write Your Letter</h2>
<label>Receiver Name</label>
<input id="receiver" placeholder="Enter receiver name" oninput="update()">
<label>Your Message</label>
<textarea id="message" placeholder="Write your own Christmas wishes..." oninput="update()">May this Christmas bring you endless happiness, love and beautiful memories. Wishing you a wonderful Christmas and a Happy New Year!</textarea>
<label>Sender Name</label>
<input id="sender" placeholder="Enter sender name" oninput="update()">
</div>

<div class="panel">
<h2>💌 3. Live Card Preview</h2>
<div id="card" class="green">
<div style="font-size:45px">🎄</div>
<h2>MERRY CHRISTMAS</h2>
<div id="cardTo">Dear Friend ❤️</div>
<div id="cardText"></div>
<div id="cardFrom">With Love</div>
<div style="margin-top:18px">❄️ ✨ ❄️</div>
</div>
<button class="action gold" onclick="downloadCard()">⬇️ Download Card Image</button>
<button class="action" onclick="shareCard()">📲 Share Card on WhatsApp</button>
</div>
</main>
<footer>Made with ❤️ | CHRISTMAS LETTERS INDIA</footer>

<script>
let design='green';
function choose(type,btn){
 design=type;
 document.querySelectorAll('.choice').forEach(x=>x.classList.remove('selected'));
 btn.classList.add('selected');
 document.getElementById('card').className=type;
}
function update(){
 let r=document.getElementById('receiver').value||'Friend';
 let s=document.getElementById('sender').value||'Your Friend';
 document.getElementById('cardTo').textContent='Dear '+r+' ❤️';
 document.getElementById('cardText').textContent=document.getElementById('message').value;
 document.getElementById('cardFrom').textContent='With Love, '+s;
}
function makeImage(){
 let c=document.createElement('canvas');
 c.width=900;c.height=1200;
 let x=c.getContext('2d');
 let colors={
 green:['#07552f','#10251a','#fff5dc'],
 red:['#9d1429','#3d0916','#fff0d0'],
 blue:['#153d75','#07172e','#ffffff'],
 pink:['#a33e72','#481d50','#fff2f7'],
 white:['#f9f7ed','#cbd4dc','#23394b'],
 santa:['#c52b26','#69131b','#ffffff']
 };
 let co=colors[design];
 let g=x.createLinearGradient(0,0,900,1200);
 g.addColorStop(0,co[0]);g.addColorStop(1,co[1]);
 x.fillStyle=g;x.fillRect(0,0,900,1200);
 x.strokeStyle='#e5c879';x.lineWidth=10;
 x.strokeRect(25,25,850,1150);
 x.strokeRect(45,45,810,1110);
 x.textAlign='center';x.fillStyle=co[2];
 x.font='85px serif';x.fillText('🎄',450,185);
 x.font='bold 65px Georgia';x.fillText('MERRY CHRISTMAS',450,290);
 x.font='40px Georgia';
 x.fillText('Dear '+(document.getElementById('receiver').value||'Friend'),450,400);
 let lines=document.getElementById('message').value.split('\n');
 x.font='34px Georgia';
 let y=510;
 lines.forEach(line=>{
  let words=line.split(' '),row='';
  words.forEach(word=>{
   let test=row?row+' '+word:word;
   if(x.measureText(test).width>740){
    if(y<990)x.fillText(row,450,y);
    y+=52;row=word;
   }else row=test;
  });
  if(row&&y<990)x.fillText(row,450,y);
  y+=70;
 });
 x.font='bold 36px Georgia';
 x.fillStyle='#e9cf83';
 x.fillText('With Love, '+(document.getElementById('sender').value||'Your Friend'),450,1080);
 x.font='26px Arial';x.fillText('CHRISTMAS LETTERS INDIA',450,1135);
 return new Promise(resolve=>c.toBlob(resolve,'image/png'));
}
async function downloadCard(){
 let blob=await makeImage();
 let url=URL.createObjectURL(blob);
 let a=document.createElement('a');
 a.href=url;a.download='Christmas-Card.png';a.click();
 setTimeout(()=>URL.revokeObjectURL(url),2000);
}
async function shareCard(){
 let blob=await makeImage();
 let file=new File([blob],'Christmas-Card.png',{type:'image/png'});
 if(navigator.canShare&&navigator.canShare({files:[file]})){
  try{await navigator.share({files:[file],title:'Merry Christmas'});}
  catch(e){}
 }else{
  await downloadCard();
  alert('Card downloaded. Attach it in WhatsApp!');
 }
}
for(let i=0;i<35;i++){
 let e=document.createElement('div');
 e.className='snow';e.textContent='❄';
 e.style.left=Math.random()*100+'vw';
 e.style.animationDuration=(5+Math.random()*8)+'s';
 e.style.animationDelay=(-Math.random()*10)+'s';
 document.body.appendChild(e);
}
update();
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(PAGE)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
