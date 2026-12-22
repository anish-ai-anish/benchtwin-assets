(function(){
'use strict';
var $=function(i){return document.getElementById(i)};
var CATS=['All','MCU','Wire','Passive','Semi','Sensor','Power'];
var CC={MCU:'#4aa8e8',Wire:'#e0b35a',Passive:'#c49a6c',Semi:'#a58be0',Sensor:'#55c9a0',Power:'#e0736a'};
// id|name|cat|shape|color|volts|mA|pins
var RAW=`arduino_uno|Arduino Uno|MCU|b|#12767d|5|50|5V,3V3,GND,D2,D9,D13,A0,A4,A5
arduino_nano|Arduino Nano|MCU|n|#1d5fa8|5|20|5V,GND,D2,D9,D13,A0,A4,A5
esp32_s3|ESP32-S3|MCU|n|#252b35|3.3|80|3V3,GND,IO1,IO2,IO4,TX,RX
rp_pico|RP Pico|MCU|n|#1f7a4a|3.3|25|VBUS,3V3,GND,GP0,GP1,GP15
stm32_blue|STM32 Blue Pill|MCU|n|#24509c|3.3|30|3V3,GND,PA0,PA9,PC13
attiny85|ATtiny85|MCU|i|#22252b|5|8|VCC,GND,PB0,PB1,PB2,PB3,PB4,RST
breadboard_830|Breadboard 830|Wire|B|#d8d5cc|0|0|+,-,A-J,1-63
breadboard_400|Breadboard 400|Wire|K|#d8d5cc|0|0|+,-,A-J,1-30
flex_wire_arc|Flex Arc Wire|Wire|w|#f08a3c|0|0|start,end
jumper_dupont|Dupont Jumper|Wire|w|#4fbf6b|0|0|A,B
res_220|220 Ω Resistor|Passive|a|#c9a574|5|22.7|1,2
res_1k|1 kΩ Resistor|Passive|a|#c9a574|5|5|1,2
res_10k|10 kΩ Resistor|Passive|a|#c9a574|5|0.5|1,2
cap_100u|100 µF Capacitor|Passive|c|#26466e|16|0|+,-
cap_ceramic|Ceramic Cap|Passive|d|#d9902f|50|0|1,2
inductor_100u|100 µH Inductor|Passive|c|#3d4a3f|0|0|1,2
diode_1n4007|1N4007 Diode|Semi|a|#2a2d33|0.7|10|A,K
zener_5v1|5.1 V Zener|Semi|a|#b5523b|5.1|5|A,K
npn_2n2222|2N2222 NPN|Semi|t|#24272e|5|10|E,B,C
pnp_2n3906|2N3906 PNP|Semi|t|#24272e|5|10|E,B,C
mosfet_irf540|IRF540 MOSFET|Semi|m|#24272e|12|100|G,D,S
ne555_ic|NE555 Timer|Semi|i|#22252b|5|6|GND,TRIG,OUT,RST,CTRL,THR,DIS,VCC
led_red|Red LED|Semi|l|#f0453a|2|15|A,K
led_green|Green LED|Semi|l|#3fe06a|2.2|15|A,K
btn_tact|Tact Button|Passive|s|#40444d|5|0|1,2,3,4
pot_10k|10 kΩ Pot|Passive|s|#2e5f9e|5|0.5|1,W,3
hc_sr04|HC-SR04|Sensor|u|#2466a8|5|15|VCC,TRIG,ECHO,GND
mpu6050|MPU6050|Sensor|p|#3552a8|3.3|3.9|VCC,GND,SCL,SDA,INT
dht22|DHT22|Sensor|s|#e4e8ea|3.3|1.5|VCC,DATA,NC,GND
ldr_5mm|LDR 5 mm|Sensor|d|#d97a52|5|1|1,2
oled_ssd1306|SSD1306 OLED|Sensor|o|#101c33|3.3|20|GND,VCC,SCL,SDA
seg7_ca|7-Segment CA|Semi|o|#3a1f22|2|80|a,b,c,d,e,f,g,dp,COM
buzzer_5v|5 V Buzzer|Passive|c|#1d1f24|5|30|+,-
lipo_1s|LiPo 1S|Power|x|#9aa3b2|3.7|0|+,-
batt_9v|9 V Battery|Power|x|#3b3f48|9|0|+,-
buck_lm2596|LM2596 Buck|Power|p|#1f5c9c|5|5|IN+,IN-,OUT+,OUT-
bldc_1000kv|BLDC 1000KV|Power|c|#8b929e|11.1|1000|U,V,W
servo_sg90|SG90 Servo|Power|s|#2b78d0|5|150|GND,VCC,SIG
l298n|L298N Driver|Power|p|#b03532|12|36|12V,GND,5V,IN1,IN2,IN3,IN4,OUT1,OUT2
relay_5v|5 V Relay|Power|s|#2f67c4|5|72|VCC,GND,IN,COM,NO,NC`;
var FALLBACK_MANIFEST=RAW.split('\n').map(function(l){var f=l.split('|');return{id:f[0],name:f[1],cat:f[2],shape:f[3],color:f[4],v:+f[5],ma:+f[6],pins:f[7].split(',')}});
var manifest=FALLBACK_MANIFEST,base='',parts=[],wires=[],sel=null,cat='All',wireMode=false,wireFrom=null,uid=0,dirty=true;

function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function serial(m){var s=$('serial');s.textContent=(s.textContent+'['+(performance.now()/1000).toFixed(2)+'] '+m+'\n').slice(-3000);s.scrollTop=s.scrollHeight}

/* ---- geometry from primitives ---- */
function rgb(h){var n=parseInt(String(h).slice(1),16)||0x888888;return[(n>>16&255)/255,(n>>8&255)/255,(n&255)/255]}
function tri(o,a,b,c,n,col){[a,b,c].forEach(function(p){o.push(p[0],p[1],p[2],n[0],n[1],n[2],col[0],col[1],col[2])})}
function box(o,x,y,z,w,h,d,c){var col=rgb(c);
 for(var ax=0;ax<3;ax++)for(var s=-1;s<2;s+=2){var u=(ax+1)%3,v=(ax+2)%3,S=[w/2,h/2,d/2],C=[x,y,z],n=[0,0,0];n[ax]=s;
  var q=[[-1,-1],[1,-1],[1,1],[-1,1]].map(function(k){var p=C.slice();p[ax]+=s*S[ax];p[u]+=k[0]*S[u];p[v]+=k[1]*S[v];return p});
  tri(o,q[0],q[1],q[2],n,col);tri(o,q[0],q[2],q[3],n,col)}}
function cyl(o,x,y,z,r,h,c){var col=rgb(c),N=14;for(var i=0;i<N;i++){var a=i/N*6.2832,b=(i+1)/N*6.2832,
 p=[x+Math.cos(a)*r,y-h/2,z+Math.sin(a)*r],q=[x+Math.cos(b)*r,y-h/2,z+Math.sin(b)*r],P=[p[0],y+h/2,p[2]],Q=[q[0],y+h/2,q[2]],n=[Math.cos((a+b)/2),0,Math.sin((a+b)/2)];
 tri(o,p,q,Q,n,col);tri(o,p,Q,P,n,col);tri(o,[x,y+h/2,z],P,Q,[0,1,0],col)}}
function spec(m){ // fallback shape -> {boxes,cyls}
 var B=[],C=[],c=m.color,s=m.shape,g='#d2b56a',k='#17191e';
 function b(){B.push([].slice.call(arguments))}function y(){C.push([].slice.call(arguments))}
 function legs(n,w,z){for(var i=0;i<n;i++)b((i-(n-1)/2)*w,.12,z,.07,.24,.07,g)}
 if(s==='b'||s==='n'){var w=s==='b'?2.6:2,d=s==='b'?1.8:.85;b(0,.14,0,w,.1,d,c);b(.15,.27,0,.55,.16,.5,k);b(-w/2+.15,.32,-d/5,.45,.26,.36,'#aab2bd');legs(10,w/11,d/2-.08);legs(10,w/11,-d/2+.08)}
 else if(s==='B'||s==='K'){var L=s==='B'?4:2.2;b(0,.08,0,L,.16,1.5,c);b(0,.17,0,L-.1,.02,.14,'#9b988f');b(0,.17,.65,L-.2,.02,.05,'#d0453a');b(0,.17,-.65,L-.2,.02,.05,'#3a6fd0')}
 else if(s==='a'){b(0,.3,0,.7,.26,.26,c);b(-.15,.3,0,.07,.28,.28,'#7a3b20');b(.1,.3,0,.07,.28,.28,k);b(0,.3,0,1.3,.05,.05,g)}
 else if(s==='c'){y(0,.55,0,.4,.8,c);y(0,.97,0,.3,.05,'#c4cad3');legs(2,.3,0)}
 else if(s==='d'){y(0,.42,0,.28,.14,c);legs(2,.25,0)}
 else if(s==='l'){y(0,.4,0,.2,.35,c);y(0,.62,0,.14,.1,c);legs(2,.2,0)}
 else if(s==='t'){y(0,.45,0,.26,.4,c);legs(3,.17,0)}
 else if(s==='m'){b(0,.5,0,.6,.6,.2,c);b(0,.98,-.05,.6,.38,.08,'#aab2bd');legs(3,.2,0)}
 else if(s==='i'){b(0,.28,0,1,.26,.5,c);legs(4,.24,.3);legs(4,.24,-.3)}
 else if(s==='u'){b(0,.45,0,2,.8,.1,c);for(var i=-1;i<2;i+=2){b(i*.55,.45,.25,.6,.6,.4,'#b9c0ca');b(i*.55,.45,.47,.4,.4,.05,k)}legs(4,.18,0)}
 else if(s==='o'){b(0,.14,0,1.4,.1,1.2,c);b(0,.23,0,1.1,.08,.7,'#06080c');b(-.2,.28,0,.5,.02,.08,'#5ad8ff');legs(4,.2,-.5)}
 else if(s==='p'){b(0,.14,0,1.5,.1,1.1,c);b(.1,.38,0,.45,.38,.45,k);y(-.48,.4,.2,.2,.45,'#c4cad3');legs(6,.22,.48)}
 else if(s==='x'){b(0,.4,0,1.4,.7,.9,c);b(-.3,.82,0,.18,.14,.18,'#d0453a');b(.3,.82,0,.18,.14,.18,k)}
 else if(s==='w'){legs(2,1.2,0)}
 else{b(0,.4,0,.9,.65,.7,c);y(.15,.85,0,.18,.25,'#dfe4ea');legs(3,.25,0)}
 return{boxes:B,cyls:C}}

/* ---- AssetGC: refcounted mesh pool, byte cap, TTL + LRU ---- */
var gl=$('gl').getContext('webgl',{antialias:true,powerPreference:'low-power'});
var AssetGC={pool:new Map(),specs:new Map(),cap:1<<20,ttl:60000,bytes:0,
 upload:function(e){var o=[],s=this.specs.get(e.id)||{};(s.boxes||[]).forEach(function(a){box.apply(null,[o].concat(a))});(s.cyls||[]).forEach(function(a){cyl.apply(null,[o].concat(a))});
  e.data=new Float32Array(o);e.count=o.length/9;e.buf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,e.buf);gl.bufferData(gl.ARRAY_BUFFER,e.data,gl.STATIC_DRAW);e.bytes=e.data.byteLength;this.bytes+=e.bytes},
 acquire:function(id){var e=this.pool.get(id);if(!e){e={id:id,ref:0};this.pool.set(id,e);this.upload(e)}e.ref++;e.last=Date.now();this.trim();return e},
 release:function(id){var e=this.pool.get(id);if(e){e.ref=Math.max(0,e.ref-1);e.last=Date.now()}},
 free:function(e){if(e.buf){gl.deleteBuffer(e.buf);this.bytes-=e.bytes}e.buf=null;e.data=null},
 drop:function(e){this.free(e);this.pool.delete(e.id);if(e.id!=='_cube')this.specs.delete(e.id)},
 trim:function(all){var me=this,now=Date.now();Array.from(this.pool.values()).filter(function(e){return!e.ref}).sort(function(a,b){return a.last-b.last}).forEach(function(e){if(all||me.bytes>me.cap||now-e.last>me.ttl)me.drop(e)});this.show()},
 show:function(){$('ram').textContent='GC '+(this.bytes/1024).toFixed(0)+' KB'+(performance.memory?' | JS '+(performance.memory.usedJSHeapSize/1048576).toFixed(0)+' MB':'')},
 suspend:function(){var me=this;this.pool.forEach(function(e){me.free(e)});this.show()},
 resume:function(){var me=this;this.pool.forEach(function(e){if(!e.buf)me.upload(e)});this.show()}};

/* ---- streaming ---- */
function getJSON(u){return fetch(u).then(function(r){if(!r.ok)throw Error('HTTP '+r.status);return r.json()})}
function loadRepo(){var u=$('repo').value.trim();if(!u)return;var b=u.replace(/\/?$/,'/');
 getJSON(b+'manifest.json').then(function(j){var list=j.components||j;if(!Array.isArray(list))throw Error('no components array');
  base=b;manifest=FALLBACK_MANIFEST.map(function(f){var r=list.find(function(x){return x.id===f.id});return r?Object.assign({},f,r):f});
  AssetGC.trim(true);grid();serial('Manifest loaded: '+list.length+' entries')}).catch(function(e){serial('Manifest failed ('+e.message+'). Using offline parts.');openTab('serial')})}
function fetchPart(m){if(AssetGC.specs.has(m.id))return Promise.resolve(m);
 var p=base&&m.file?getJSON(base+m.file).catch(function(e){serial(m.id+' stream failed: '+e.message);return null}):Promise.resolve(null);
 return p.then(function(j){var ok=j&&(j.boxes||j.cyls);AssetGC.specs.set(m.id,ok?j:spec(m));return j&&j.pins?Object.assign({},m,{pins:j.pins}):m})}

/* ---- actions ---- */
var epoch=0,pending=0;
function place(m){if(parts.length+pending>=30){serial('Bench full (30 parts)');return}var ep=epoch;pending++;
 fetchPart(m).then(function(mm){pending--;if(ep!==epoch)return;AssetGC.acquire(m.id);
  var i=0;while(parts.some(function(p){return p.slot===i}))i++;
  var p={uid:++uid,slot:i,m:mm,x:(i%5-2)*2.6,z:(Math.floor(i/5)%6)*2-2};
  parts.push(p);if(m.id==='flex_wire_arc')wires.push({uid:p.uid,own:p,start:[p.x-.6,.2,p.z],end:[p.x+.6,.2,p.z],arc:1.2,color:mm.color,label:'Flex arc '+p.uid});
  select(p);serial('Placed '+mm.name);refresh()})}
function select(p){sel=p;var m=p&&p.m;$('selName').textContent=m?m.name:'No part selected';
 $('pins').innerHTML=m?m.pins.map(function(n){return'<span>'+esc(n)+'</span>'}).join(''):'';
 $('volt').textContent=(m?+m.v||0:0).toFixed(2);$('amp').textContent=(m?+m.ma||0:0).toFixed(1);arcUI();dirty=true}
function arcUI(){var box_=$('arc');box_.innerHTML='';var w=sel&&wires.find(function(w){return w.uid===sel.uid&&w.own===sel});if(!w)return;
 [['Start x','start',-7,7],['Arc height','arc',0,4],['End x','end',-7,7]].forEach(function(c){var l=document.createElement('label'),r=document.createElement('input');l.textContent=c[0];r.type='range';r.min=c[2];r.max=c[3];r.step=.1;r.value=c[1]==='arc'?w.arc:w[c[1]][0];
  r.oninput=function(){if(c[1]==='arc')w.arc=+r.value;else w[c[1]][0]=+r.value;dirty=true};l.appendChild(r);box_.appendChild(l)})}
function tapPart(p){if(wireMode){if(!wireFrom){wireFrom=p;serial('Wire from '+p.m.name+', tap the second part')}else if(wireFrom!==p){
  wires.push({a:wireFrom,b:p,start:[wireFrom.x,.6,wireFrom.z],end:[p.x,.6,p.z],arc:1.4,color:['#f08a3c','#4fbf6b','#4aa8e8'][wires.length%3],label:wireFrom.m.name+' to '+p.m.name});wireFrom=null;refresh()}}select(p)}
function refresh(){$('log').innerHTML=wires.map(function(w){return'<div>'+esc(w.label)+'</div>'}).join('')||'No wires yet';
 $('code').textContent='// Starter sketch, pin mapping is yours to set\n'+parts.map(function(p){return'// '+p.uid+': '+p.m.name+' ['+p.m.pins.join(', ')+']'}).join('\n')+'\n\nvoid setup() {\n  Serial.begin(115200);\n}\n\nvoid loop() {\n}\n';
 var h=Math.ceil(parts.length/4)*44+10,pos=function(p){var i=parts.indexOf(p);return[10+(i%4)*120,10+Math.floor(i/4)*44]};
 $('schem').innerHTML=parts.length?'<svg width="480" height="'+h+'">'+wires.filter(function(w){return w.a}).map(function(w){var a=pos(w.a),b=pos(w.b);return'<path d="M'+(a[0]+50)+' '+(a[1]+13)+'L'+(b[0]+50)+' '+(b[1]+13)+'" stroke="'+w.color+'"/>'}).join('')+parts.map(function(p){var q=pos(p);return'<rect x="'+q[0]+'" y="'+q[1]+'" width="104" height="28" rx="4" fill="#1c2431" stroke="#56708f"/><text x="'+(q[0]+5)+'" y="'+(q[1]+18)+'" fill="#d9e2ee">'+esc(p.m.name.slice(0,15))+'</text>'}).join('')+'</svg>':'Place parts to draw the schematic.';dirty=true}
function clearAll(){epoch++;parts.forEach(function(p){AssetGC.release(p.m.id)});parts=[];wires=[];wireFrom=null;select(null);refresh();AssetGC.trim(true);serial('Bench cleared')}

/* ---- UI ---- */
function grid(){var q=$('search').value.toLowerCase(),g=$('grid');g.innerHTML='';
 manifest.forEach(function(m){if(cat!=='All'&&m.cat!==cat||(m.name+' '+m.id).toLowerCase().indexOf(q)<0)return;var b=document.createElement('button');b.textContent=m.name;b.style.setProperty('--c',CC[m.cat]);b.onclick=function(){place(m)};g.appendChild(b)});
 if(!g.firstChild)g.textContent='No parts match.'}
CATS.forEach(function(c){var b=document.createElement('button');b.textContent=c;if(c===cat)b.className='on';b.onclick=function(){cat=c;Array.from($('chips').children).forEach(function(x){x.className=x===b?'on':''});grid()};$('chips').appendChild(b)});
$('search').oninput=grid;$('load').onclick=loadRepo;
$('sweep').onclick=function(){var n=AssetGC.pool.size;AssetGC.trim(true);serial('Sweep freed '+(n-AssetGC.pool.size)+' meshes')};
$('clear').onclick=clearAll;
$('wire').onclick=function(){wireMode=!wireMode;wireFrom=null;this.textContent='Wire '+(wireMode?'on':'off');this.className='grow'+(wireMode?' on':'')};
function openTab(t){['code','serial','schem'].forEach(function(i){var on=i===t&&!$(i).classList.contains('show');$(i).classList.toggle('show',on);document.querySelector('[data-t='+i+']').className=on?'on':''});dirty=true}
Array.from(document.querySelectorAll('nav button')).forEach(function(b){b.onclick=function(){openTab(b.getAttribute('data-t'))}});

/* ---- renderer ---- */
if(!gl){$('hint').textContent='WebGL is unavailable. Enable hardware acceleration in the app builder.';return}
var prog=gl.createProgram();
[[gl.VERTEX_SHADER,'attribute vec3 p,n,c;uniform mat4 m;uniform vec3 o,s;uniform float l;varying vec3 v;void main(){v=c*(.45+.55*max(dot(n,normalize(vec3(.4,.8,.5))),0.))+l;gl_Position=m*vec4(p*s+o,1.);}'],
 [gl.FRAGMENT_SHADER,'precision mediump float;varying vec3 v;void main(){gl_FragColor=vec4(v,1.);}']].forEach(function(a){var s=gl.createShader(a[0]);gl.shaderSource(s,a[1]);gl.compileShader(s);gl.attachShader(prog,s)});
gl.linkProgram(prog);gl.useProgram(prog);
var A=['p','n','c'].map(function(n){var i=gl.getAttribLocation(prog,n);gl.enableVertexAttribArray(i);return i});
var U={};['m','o','s','l'].forEach(function(n){U[n]=gl.getUniformLocation(prog,n)});
AssetGC.specs.set('_cube',{boxes:[[0,0,0,1,1,1,'#ffffff']]});AssetGC.specs.set('_floor',{boxes:[[0,-.1,2,15,.1,13,'#202936']]});
for(var gx=-7;gx<=7;gx++)AssetGC.specs.get('_floor').boxes.push([gx,-.045,2,.02,.01,13,'#344256']);
var cube=AssetGC.acquire('_cube'),floor=AssetGC.acquire('_floor');
// colored cubes for wires
function colorCube(c){var id='_w'+c;if(!AssetGC.pool.has(id)){AssetGC.specs.set(id,{boxes:[[0,0,0,1,1,1,c]]});AssetGC.acquire(id)}return AssetGC.pool.get(id)}
function draw(e,o,s,l){if(!e||!e.buf)return;gl.bindBuffer(gl.ARRAY_BUFFER,e.buf);A.forEach(function(a,i){gl.vertexAttribPointer(a,3,gl.FLOAT,false,36,i*12)});gl.uniform3fv(U.o,o);gl.uniform3fv(U.s,s);gl.uniform1f(U.l,l);gl.drawArrays(gl.TRIANGLES,0,e.count)}
var yaw=.5,pitch=.75,dist=13;
function mul(a,b){var r=new Float32Array(16);for(var i=0;i<4;i++)for(var j=0;j<4;j++)for(var k=0;k<4;k++)r[i*4+j]+=a[k*4+j]*b[i*4+k];return r}
function persp(asp){var f=2.4,n=.5,F=80,P=new Float32Array([f/asp,0,0,0,0,f,0,0,0,0,(F+n)/(n-F),-1,0,0,2*F*n/(n-F),0]),
 cy=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch),
 V=new Float32Array([cy,-sy*sp,sy*cp,0,0,cp,sp,0,-sy,-cy*sp,cy*cp,0,0,0,-dist,1]);return mul(P,mul(V,new Float32Array([1,0,0,0,0,1,0,0,0,0,1,0,0,0,-1,1])))}
function ortho(asp,top){var h=6.5,w=h*asp;if(w<7){w=7;h=w/asp}
 return new Float32Array(top?[1/w,0,0,0,0,0,-.02,0,0,-1/h,0,0,0,1/h,0,1]:[1/w,0,0,0,0,1/h,0,0,0,0,-.02,0,0,-1/h*1.5,0,1])}
var mainVP;
function render(){var cv=$('gl'),r=Math.min(devicePixelRatio||1,1.25),W=Math.round(cv.clientWidth*r),H=Math.round(cv.clientHeight*r);if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H}
 var L=Math.round(W*.64),T=Math.round(H/2);gl.enable(gl.DEPTH_TEST);gl.enable(gl.SCISSOR_TEST);
 [[0,0,L,H,0],[L,H-T,W-L,T,1],[L,0,W-L,H-T,2]].forEach(function(v){gl.viewport(v[0],v[1],v[2],v[3]);gl.scissor(v[0],v[1],v[2],v[3]);gl.clearColor(.067,.09,.125,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
  var m=v[4]?ortho(v[2]/v[3],v[4]===1):persp(v[2]/v[3]);if(!v[4])mainVP=m;gl.uniformMatrix4fv(U.m,false,m);draw(floor,[0,0,0],[1,1,1],0);
  parts.forEach(function(p){draw(AssetGC.pool.get(p.m.id),[p.x,0,p.z],[1,1,1],p===sel?.18:0)});
  wires.forEach(function(w){var e=colorCube(w.color),a=w.start,b=w.end;for(var i=0;i<=36;i++){var t=i/36;draw(e,[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t+4*w.arc*t*(1-t),a[2]+(b[2]-a[2])*t],[.09,.09,.09],.05)}})})}
var last=0;(function loop(t){requestAnimationFrame(loop);if(dirty&&!document.hidden&&t-last>=32){last=t;dirty=false;render()}})(0);

/* ---- touch: orbit, pinch, tap ---- */
var cv=$('gl'),pts=new Map(),moved=0,pinch=0;
cv.onpointerdown=function(e){cv.setPointerCapture(e.pointerId);if(!pts.size)moved=0;pts.set(e.pointerId,[e.clientX,e.clientY]);pinch=0};
cv.onpointermove=function(e){var o=pts.get(e.pointerId);if(!o)return;var dx=e.clientX-o[0],dy=e.clientY-o[1];pts.set(e.pointerId,[e.clientX,e.clientY]);moved+=Math.abs(dx)+Math.abs(dy);
 if(pts.size===1){yaw+=dx*.008;pitch=Math.max(.15,Math.min(1.45,pitch+dy*.006))}else{var v=Array.from(pts.values()),d=Math.hypot(v[0][0]-v[1][0],v[0][1]-v[1][1]);if(pinch)dist=Math.max(5,Math.min(28,dist*pinch/d));pinch=d;moved=99}dirty=true};
cv.onpointercancel=function(e){pts.delete(e.pointerId);pinch=0};
cv.onpointerup=function(e){pts.delete(e.pointerId);pinch=0;if(moved>8||!mainVP)return;var R=cv.getBoundingClientRect(),x=e.clientX-R.left,y=e.clientY-R.top,w=R.width*.64,best=null,bd=40;if(x>w)return;
 parts.forEach(function(p){var m=mainVP,v=[p.x,.35,p.z],c=[0,1,3].map(function(j){return m[j]*v[0]+m[4+j]*v[1]+m[8+j]*v[2]+m[12+j]});var d=Math.hypot((c[0]/c[2]+1)/2*w-x,(1-c[1]/c[2])/2*R.height-y);if(c[2]>0&&d<bd){bd=d;best=p}});if(best)tapPart(best)};
addEventListener('resize',function(){dirty=true});
if(window.ResizeObserver)new ResizeObserver(function(){dirty=true}).observe($('stage'));
document.addEventListener('visibilitychange',function(){if(document.hidden)AssetGC.suspend();else{AssetGC.resume();dirty=true}});
cv.addEventListener('webglcontextlost',function(e){e.preventDefault();serial('Graphics context lost. Reopen the app.')});
setInterval(function(){AssetGC.trim()},10000);
grid();refresh();AssetGC.show();serial('Ready with '+manifest.length+' offline parts');
})();
