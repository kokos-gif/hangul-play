const FEATURE_LABEL={shell:'등껍질',web:'물갈퀴',claw:'발톱',wing:'날개',root:'뿌리',wax:'매끈한 잎',beak:'부리',fur:'털',thorn:'가시'};
const PART_LABEL={roof:'지붕',wall:'벽',anchor:'받침',window:'창',shade:'그늘막'};
function actionRow(box){const row=document.createElement('div');row.className='labactions';box.appendChild(row);return row}
function simpleButton(row,text,fn,cls){const b=labButton(text,cls||'labbtn');b.onclick=fn;row.appendChild(b);return b}

ENGINES.mix=function(r){
  bubble(r.q);const box=labBox('mixlab'),bench=document.createElement('div');bench.className='mixbench';box.appendChild(bench);let poured=new Set(),landed=new Set(),mixed=false;
  const mk=(key)=>{const wrap=document.createElement('button');wrap.className='pourbtn';wrap.innerHTML='<div class="beaker" style="--liquid:'+D.colors[key].hex+'"><div class="liquid"></div></div><span>'+D.colors[key].label+' 비커</span>';
    wrap.onclick=()=>{if(G.busy||poured.has(key))return;poured.add(key);wrap.classList.add('pouring');later(()=>{landed.add(key);wrap.classList.remove('pouring');wrap.classList.add('poured');wrap.querySelector('.beaker').classList.add('empty');if(!mixed)status.textContent=D.colors[key].label+' 물을 부었어!';stir.disabled=landed.size<2},550)};return wrap};
  bench.appendChild(mk(r.a));const target=document.createElement('div');target.className='beaker mix';target.style.setProperty('--liquid',D.colors[r.result].hex);target.innerHTML='<div class="liquid"></div>';bench.appendChild(target);bench.appendChild(mk(r.b));
  const stir=labButton('↻ 저어 섞기','labbtn');stir.disabled=true;stir.onclick=()=>{if(mixed)return;mixed=true;target.classList.add('filled');target.querySelector('.liquid').style.background=D.colors[r.result].hex;status.textContent=D.colors[r.result].label+'색이 나타났어!';stir.disabled=true;done.disabled=false;tone(420,.25,.08,'triangle')};box.appendChild(stir);
  const status=statusEl(box,'비커를 하나씩 눌러 가운데에 부어 보자!'),done=finishButton(box,()=>{if(!mixed)return;experimentDone(r.fact)},'관찰 기록');done.disabled=true;speak(r.q);
};

ENGINES.float=function(r){
  bubble(r.q);const box=labBox('floatlab'),pred=document.createElement('div');pred.className='predictrow';box.appendChild(pred);let prediction=null,tested=false;
  simpleButton(pred,'물 위에 떠요',()=>{prediction=true;markPred()},'labbtn alt');simpleButton(pred,'물속에 가라앉아요',()=>{prediction=false;markPred()},'labbtn alt');
  function markPred(){[...pred.children].forEach((b,i)=>b.classList.toggle('on',(i===0)===prediction));drop.disabled=false;status.textContent='좋아! 이제 물에 넣어 확인해 보자.'}
  const tank=document.createElement('div');tank.className='watertank';const obj=document.createElement('div');obj.className='testobject '+r.shape;obj.textContent=r.obj;tank.appendChild(obj);box.appendChild(tank);
  const drop=labButton('↓ 물에 넣기','labbtn');drop.disabled=true;drop.onclick=()=>{if(tested)return;tested=true;obj.classList.add(r.floats?'float':'sink');later(()=>{status.textContent=r.floats?'물 위에 떴어!':'물속으로 가라앉았어!';done.disabled=false},1100)};box.appendChild(drop);
  const status=statusEl(box,D.phrase.predict),done=finishButton(box,()=>{if(tested)experimentDone(r.fact)},'결과 기록');done.disabled=true;speak(r.q);
};

ENGINES.melt=function(r){
  bubble(r.q);const box=labBox('meltlab');let prediction=null,tested=false;const pred=document.createElement('div');pred.className='predictrow';box.appendChild(pred);
  simpleButton(pred,r.warm+'이 빨라요',()=>choose('warm'),'labbtn alt');simpleButton(pred,r.cool+'이 빨라요',()=>choose('cool'),'labbtn alt');
  function choose(v){prediction=v;[...pred.children].forEach((b,i)=>b.classList.toggle('on',(i===0)===(v==='warm')));run.disabled=false;status.textContent='두 얼음을 함께 관찰해 확인해 보자!'}
  const pair=document.createElement('div');pair.className='meltpair';box.appendChild(pair);
  const mk=(label,rate)=>{const cell=document.createElement('div');cell.className='meltcell';cell.innerHTML='<div class="meltlabel">'+label+'</div><div class="ice"></div><div class="meltbar"><span></span></div>';pair.appendChild(cell);return{cell,rate}};
  const warm=mk(r.warm,r.warmRate),cool=mk(r.cool,r.coolRate);const run=labButton('▶ 함께 관찰','labbtn');run.disabled=true;run.onclick=()=>{if(tested)return;tested=true;[warm,cool].forEach(x=>{x.cell.querySelector('.meltbar span').style.width=(x.rate*9)+'%';const ice=x.cell.querySelector('.ice');ice.style.setProperty('--ice-scale',String(1-x.rate*.055));ice.style.setProperty('--ice-opacity',String(1-x.rate*.05));ice.classList.add('melting')});later(()=>{status.textContent=r.warm+' 쪽 얼음이 더 많이 녹았어!';done.disabled=false},1250)};box.appendChild(run);
  const status=statusEl(box,D.phrase.predict),done=finishButton(box,()=>{if(tested)experimentDone(r.fact)},'비교 기록');done.disabled=true;speak(r.q);
};

ENGINES.grow=function(r){
  bubble(r.q);const box=labBox('growlab'),stage=document.createElement('div');stage.className='plantstage';stage.innerHTML='<div class="sunball"></div><div class="waterdrops">물</div><div class="stem"></div><div class="pot"></div>';box.appendChild(stage);
  let water=r.startWater,light=r.startLight,day=0;const actions=actionRow(box),waterBtn=simpleButton(actions,'물 주기',()=>{water=true;waterBtn.classList.add('on');stage.querySelector('.waterdrops').classList.add('on');status.textContent='물이 준비됐어!'}),lightBtn=simpleButton(actions,'빛 켜기',()=>{light=true;lightBtn.classList.add('on');stage.querySelector('.sunball').classList.add('on');status.textContent='빛이 준비됐어!'}),dayBtn=simpleButton(actions,'다음 날 관찰',()=>{
    if(!water||!light){retryVoice();status.textContent='물과 빛이 모두 있는지 살펴보자!';return}day++;stage.querySelector('.stem').className='stem grow'+Math.min(day,3);status.textContent=day+'일째, 식물이 자랐어!';if(day>=3){dayBtn.disabled=true;done.disabled=false}});
  if(water){waterBtn.classList.add('on');stage.querySelector('.waterdrops').classList.add('on')}if(light){lightBtn.classList.add('on');stage.querySelector('.sunball').classList.add('on')}
  const status=statusEl(box,'물과 빛을 준비하고 날마다 관찰해 보자!'),done=finishButton(box,()=>{if(day>=3)experimentDone(r.fact)},'성장 기록');done.disabled=true;speak(r.q);
};

ENGINES.biomimic=function(r){
  bubble(r.q);const box=labBox('designlab'),title=document.createElement('div');title.className='labtitle';title.textContent=r.problem;box.appendChild(title);const board=document.createElement('div');board.className='designboard';board.innerHTML='<div class="device"></div>';box.appendChild(board);let selected=null,tested=false;
  const row=document.createElement('div');row.className='labrow';box.appendChild(row);shuffle(r.opts.slice()).forEach(v=>{const b=document.createElement('button');b.className='featurebtn';b.textContent=FEATURE_LABEL[v];b.dataset.v=v;b.onclick=()=>{selected=v;row.querySelectorAll('button').forEach(x=>x.classList.remove('on','bad'));b.classList.add('on');board.querySelector('.device').style.setProperty('--feature','"'+FEATURE_LABEL[v]+'"');test.disabled=false};row.appendChild(b)});
  const test=labButton('▶ 도구 시험','labbtn');test.disabled=true;test.onclick=()=>{board.classList.add('testing');later(()=>board.classList.remove('testing'),1400);if(selected===r.answer){tested=true;status.textContent='문제를 해결했어!';done.disabled=false}else{row.querySelector('[data-v="'+selected+'"]').classList.add('bad');retryVoice();status.textContent='도구가 잘 작동하지 않아. 다른 생김새를 붙여 보자!'}};box.appendChild(test);
  const status=statusEl(box,'생김새를 골라 도구에 붙여 보자!'),done=finishButton(box,()=>{if(tested)experimentDone(r.fact)},'설계 기록');done.disabled=true;speak(r.q);
};

ENGINES.weather=function(r){
  bubble(r.q);const box=labBox('weatherlab'),windowEl=document.createElement('div');windowEl.className='weatherwindow';windowEl.style.setProperty('--cloud-opacity',String(.25+r.cloud*.35));windowEl.style.setProperty('--rain-opacity',String(r.rain*.5));windowEl.style.setProperty('--wind-speed',(1.2-r.wind*.35)+'s');windowEl.innerHTML='<div class="cloudshape"></div><div class="raindrops">방울 방울</div><div class="windsock"></div>';box.appendChild(windowEl);
  const record=document.createElement('div');record.className='recordstrip';box.appendChild(record);let seen=new Set();const row=document.createElement('div');row.className='labrow';box.appendChild(row);
  const sensors=[['temp','온도계',r.temp+'도'],['wind','바람자루',['고요','약한 바람','센 바람'][r.wind]],['rain','빗물통',['비 없음','약한 비','많은 비'][r.rain]]];
  sensors.forEach(([key,label,value])=>{const b=document.createElement('button');b.className='sensor';b.textContent=label;b.onclick=()=>{if(seen.has(key))return;seen.add(key);b.classList.add('read');const s=document.createElement('span');s.textContent=value;record.appendChild(s);status.textContent=label+' 관찰: '+value;if(seen.size===3)done.disabled=false};row.appendChild(b)});
  const status=statusEl(box,'관측 도구 세 개를 모두 눌러 보자!'),done=finishButton(box,()=>{if(seen.size===3)experimentDone(r.fact)},'날씨 기록');done.disabled=true;speak(r.q);
};

ENGINES.sunshade=function(r){
  bubble(r.q);const box=labBox('sunshadelab'),pair=document.createElement('div');pair.className='sunshadepair';box.appendChild(pair);let tested=false;
  const mk=(kind,label,temp)=>{const z=document.createElement('div');z.className='tempzone '+kind;z.innerHTML='<div class="labtitle">'+label+'</div><div class="samplechip">'+r.material+'</div><div class="thermo"><span></span></div><div class="tempread">?</div>';pair.appendChild(z);return{z,temp}};
  const sun=mk('sun','햇빛',r.sun),shade=mk('shade','그늘',r.shade);const test=labButton('▶ 같은 시간 기다리기','labbtn');test.onclick=()=>{if(tested)return;tested=true;[sun,shade].forEach(x=>{x.z.querySelector('.thermo span').style.height=Math.min(92,x.temp*2.3)+'%';x.z.querySelector('.tempread').textContent=x.temp+'도'});later(()=>{status.textContent='햇빛 쪽 온도 막대가 더 높아!';done.disabled=false},1200)};box.appendChild(test);
  const status=statusEl(box,'두 곳을 같은 시간 동안 비교해 보자!'),done=finishButton(box,()=>{if(tested)experimentDone(r.fact)},'온도 기록');done.disabled=true;speak(r.q);
};

ENGINES.shadow_lab=function(r){
  bubble(r.q);const box=labBox('shadowlab'),bench=document.createElement('div');bench.className='shadowbench';bench.innerHTML='<div class="beam"></div><div class="flashlight"></div><div class="shadowobject"></div><div class="screen"><div class="shadowshape"></div></div>';box.appendChild(bench);
  const status=statusEl(box,'손전등과 물체의 관계를 조절해 보자!'),done=finishButton(box,()=>{if(!done.disabled)experimentDone(r.fact)},'그림자 기록');done.disabled=true;
  let size=1,pos=0;function draw(){bench.style.setProperty('--light-x','calc(4*var(--u))');bench.style.setProperty('--object-x','48%');bench.style.setProperty('--shadow-size','calc('+(5+size*2)+'*var(--u))');bench.style.setProperty('--shadow-left',(50+pos*22)+'%');const ok=(r.target==='bigger'&&size>=2)||(r.target==='smaller'&&size<=0)||(r.target==='left'&&pos<=-1)||(r.target==='right'&&pos>=1);done.disabled=!ok;if(ok)status.textContent='목표 그림자를 만들었어!'}draw();
  const row=actionRow(box);simpleButton(row,'그림자 크게',()=>{size=Math.min(3,size+1);draw()});simpleButton(row,'그림자 작게',()=>{size=Math.max(0,size-1);draw()});simpleButton(row,'그림자 왼쪽',()=>{pos=Math.max(-1,pos-1);draw()});simpleButton(row,'그림자 오른쪽',()=>{pos=Math.min(1,pos+1);draw()});
  speak(r.q);
};

ENGINES.force=function(r){
  bubble(r.q);const box=labBox('forcelab'),track=document.createElement('div');track.className='track';track.innerHTML='<div class="car"></div><div class="distanceMarks">0　1　2　3　4　5　6　7　8　9</div>';box.appendChild(track);const bars=document.createElement('div');bars.className='resultbars';bars.innerHTML='<div class="resultbar" data-k="weak">약하게</div><div class="resultbar" data-k="strong">세게</div>';box.appendChild(bars);let ran=new Set();
  const run=(kind,dist)=>{const car=track.querySelector('.car');car.style.transition='none';car.style.left='calc(1*var(--u))';void car.offsetWidth;car.style.transition='left 1s';car.style.left='calc('+(2+dist*4.3)+'*var(--u))';tone(kind==='weak'?220:360,.18,kind==='weak'?.05:.11,'triangle');later(()=>{ran.add(kind);bars.querySelector('[data-k="'+kind+'"]').style.height='calc('+(2+dist)+'*var(--u))';status.textContent=(kind==='weak'?'약한':'센')+' 밀기: '+dist+'칸';if(ran.size===2)done.disabled=false},1050)};
  const row=actionRow(box);simpleButton(row,'약하게 밀기',()=>run('weak',r.weak));simpleButton(row,'세게 밀기',()=>run('strong',r.strong));const status=statusEl(box,'두 가지 힘을 모두 시험해 보자!'),done=finishButton(box,()=>{if(ran.size===2)experimentDone(r.fact)},'거리 비교');done.disabled=true;speak(r.q);
};

ENGINES.vibration=function(r){
  bubble(r.q);const box=labBox('vibelab'),v=document.createElement('div');v.className='vibebox';v.innerHTML='<div class="vibestring"></div><div class="vibedots">공기 · · ·</div>';box.appendChild(v);let tried=new Set();
  const pluck=(kind)=>{const s=v.querySelector('.vibestring'),dots=v.querySelector('.vibedots');s.className='vibestring '+kind;dots.classList.add('show');tone(r.freq,.45,kind==='strong'?.14:.05,'sine');later(()=>{s.className='vibestring';dots.classList.remove('show');tried.add(kind);status.textContent=(kind==='strong'?'큰':'작은')+' 떨림을 관찰했어!';if(tried.size===2)done.disabled=false},1100)};
  const row=actionRow(box);simpleButton(row,'살짝 튕기기',()=>pluck('gentle'));simpleButton(row,'세게 튕기기',()=>pluck('strong'));const status=statusEl(box,'약한 떨림과 큰 떨림을 비교해 보자!'),done=finishButton(box,()=>{if(tried.size===2)experimentDone(r.fact)},'떨림 기록');done.disabled=true;speak(r.q);
};

ENGINES.material=function(r){
  bubble(r.q);const box=labBox('materiallab'),sample=document.createElement('div');sample.className='materialsample';sample.textContent=r.material;box.appendChild(sample);const cards=document.createElement('div');cards.className='observationcards';box.appendChild(cards);let tested=new Set();
  const test=(kind,label,result)=>{sample.className='materialsample '+kind;tone(kind==='press'?180:kind==='bend'?300:430,.15,.05,'triangle');if(!tested.has(kind)){tested.add(kind);const s=document.createElement('span');s.textContent=label+': '+result;cards.appendChild(s)}status.textContent=result;if(tested.size===3)done.disabled=false};
  const row=actionRow(box);simpleButton(row,'구부려 보기',()=>test('bend','구부림',r.bend));simpleButton(row,'눌러 보기',()=>test('press','누름',r.press));simpleButton(row,'물 떨어뜨리기',()=>test('wet','물',r.water));const status=statusEl(box,'세 가지 시험을 모두 해 보자!'),done=finishButton(box,()=>{if(tested.size===3)experimentDone(r.fact)},'성질 기록');done.disabled=true;speak(r.q);
};

ENGINES.waterway=function(r){
  bubble(r.q);const box=labBox('waterwaylab'),field=document.createElement('div');field.className='waterfield';field.innerHTML='<div class="raincloud"></div><div class="flowtiles"></div><div class="waterdrop"></div><div class="flowerbed">꽃밭</div>';box.appendChild(field);const tiles=field.querySelector('.flowtiles');let state=[1,1,1],success=false;
  state.forEach((v,i)=>{const b=document.createElement('button');b.className='flowtile';b.setAttribute('aria-label',(i+1)+'번 물길판');b.onclick=()=>{state[i]*=-1;b.classList.toggle('flip',state[i]===-1)};tiles.appendChild(b)});
  const rain=labButton('비 내리고 시험','labbtn');rain.onclick=()=>{const drop=field.querySelector('.waterdrop');drop.style.left='calc(5*var(--u))';drop.style.top='calc(7*var(--u))';let i=0;const step=()=>{if(i<3){drop.style.left='calc('+(14+i*10)+'*var(--u))';drop.style.top='calc('+(state[i]===1?11:5)+'*var(--u))';i++;later(step,470)}else{success=state.every((v,j)=>v===r.path[j]);if(success){drop.style.left='calc(42*var(--u))';drop.style.top='calc(15*var(--u))';field.querySelector('.flowerbed').classList.add('wet');status.textContent='물이 꽃밭에 도착했어!';done.disabled=false}else{status.textContent='물이 다른 곳으로 갔어. 길판을 돌려 다시 시험해 보자!';retryVoice()}}};step()};box.appendChild(rain);
  const status=statusEl(box,'길판을 눌러 방향을 바꿀 수 있어!'),done=finishButton(box,()=>{if(success)experimentDone(r.fact)},'설계 기록');done.disabled=true;speak(r.q);
};

ENGINES.habitat=function(r){
  bubble(r.q);const box=labBox('habitatlab'),stage=document.createElement('div');stage.className='habitatstage';stage.innerHTML='<div class="animalcard">'+r.animal+'</div>';box.appendChild(stage);let placed=new Set();const row=document.createElement('div');row.className='labrow';box.appendChild(row);
  shuffle(r.options.slice()).forEach(v=>{const b=document.createElement('button');b.className='supplybtn';b.textContent=v;b.onclick=()=>{if(r.needs.includes(v)){placed.add(v);b.classList.add('used');const s=document.createElement('div');s.className='placedneed';s.textContent=v;stage.appendChild(s);status.textContent=v+'을 놓았어!';if(placed.size===r.needs.length){stage.querySelector('.animalcard').classList.add('pulse');done.disabled=false}}else{b.classList.add('bad');retryVoice();status.textContent=r.animal+'에게 필요한 것을 다시 관찰해 보자!'}};row.appendChild(b)});
  const status=statusEl(box,'먹이, 물, 숨을 곳을 차례로 놓아 보자!'),done=finishButton(box,()=>{if(placed.size===r.needs.length)experimentDone(r.fact)},'서식지 기록');done.disabled=true;speak(r.q);
};

ENGINES.weather_chart=function(r){
  bubble(r.q);const box=labBox('chartlab'),chart=document.createElement('div');chart.className='chartboard';box.appendChild(chart);const info={sun:['맑음',65],cloud:['구름',45],rain:['비',75],wind:['바람',55],cold:['추움',25],mild:['선선',48],warm:['따뜻',72]};
  r.days.forEach((d,i)=>{const col=document.createElement('div');col.className='daycol';col.style.setProperty('--bar-height','calc('+info[d][1]/6+'*var(--u))');col.innerHTML='<div class="dayicon"></div><div class="daybar"></div><div class="daylabel">'+(i+1)+'일</div>';chart.appendChild(col)});let day=0;
  const next=labButton('다음 날 관찰','labbtn');next.onclick=()=>{if(day>=4)return;const col=chart.children[day],d=r.days[day];col.classList.add('revealed');col.querySelector('.dayicon').textContent=info[d][0];day++;status.textContent=day+'일째 날씨를 기록했어!';if(day===4){next.disabled=true;done.disabled=false}};box.appendChild(next);const status=statusEl(box,'첫날부터 차례로 관찰해 보자!'),done=finishButton(box,()=>{if(day===4)experimentDone(r.fact)},'표 완성');done.disabled=true;speak(r.q);
};

ENGINES.shelter=function(r){
  bubble(r.q);const box=labBox('shelterlab'),stage=document.createElement('div');stage.className='shelterstage';stage.innerHTML='<div class="housebase"></div><div class="part roof"></div><div class="part wall"></div><div class="part anchor"></div><div class="part window"></div><div class="part shade"></div><div class="hazardfx"></div>';box.appendChild(stage);let chosen=new Set(),passed=false;const row=document.createElement('div');row.className='labrow';box.appendChild(row);
  r.options.forEach(v=>{const b=document.createElement('button');b.className='supplybtn';b.textContent=PART_LABEL[v];b.onclick=()=>{if(chosen.has(v)){chosen.delete(v);b.classList.remove('used');stage.querySelector('.part.'+v).classList.remove('on')}else{chosen.add(v);b.classList.add('used');stage.querySelector('.part.'+v).classList.add('on')}};row.appendChild(b)});
  const test=labButton('날씨 켜서 시험','labbtn');test.onclick=()=>{const fx=stage.querySelector('.hazardfx');fx.textContent={rain:'비 비 비',wind:'바람 바람',sun:'햇빛',cold:'찬바람',storm:'비와 센 바람'}[r.hazard];fx.classList.add('run');later(()=>fx.classList.remove('run'),1500);passed=r.required.every(v=>chosen.has(v));if(passed){status.textContent='집이 날씨를 견뎠어!';done.disabled=false}else{retryVoice();status.textContent='집에 필요한 부분을 더 붙이고 다시 시험해 보자!'}};box.appendChild(test);
  const status=statusEl(box,'재료를 눌러 집 모형에 붙여 보자!'),done=finishButton(box,()=>{if(passed)experimentDone(r.fact)},'설계 완료');done.disabled=true;speak(r.q);
};

ENGINES.ramp=function(r){
  bubble(r.q);const box=labBox('ramplab'),stage=document.createElement('div');stage.className='rampstage';stage.innerHTML='<div class="rampline"></div><div class="rampcar"></div>';box.appendChild(stage);const bars=document.createElement('div');bars.className='resultbars';bars.innerHTML='<div class="resultbar" data-k="low">낮은 길</div><div class="resultbar" data-k="high">높은 길</div>';box.appendChild(bars);let ran=new Set();
  const run=(kind,dist,angle)=>{stage.style.setProperty('--ramp-angle',angle+'deg');stage.style.setProperty('--car-end','calc('+(5+dist*4)+'*var(--u))');const car=stage.querySelector('.rampcar');car.classList.remove('roll');void car.offsetWidth;car.classList.add('roll');later(()=>{ran.add(kind);bars.querySelector('[data-k="'+kind+'"]').style.height='calc('+(2+dist)+'*var(--u))';status.textContent=(kind==='low'?'낮은':'높은')+' 경사로: '+dist+'칸';if(ran.size===2)done.disabled=false},1100)};
  const row=actionRow(box);simpleButton(row,'낮은 경사로 굴리기',()=>run('low',r.low,-12));simpleButton(row,'높은 경사로 굴리기',()=>run('high',r.high,-28));const status=statusEl(box,'두 높이에서 같은 자동차를 굴려 보자!'),done=finishButton(box,()=>{if(ran.size===2)experimentDone(r.fact)},'거리 비교');done.disabled=true;speak(r.q);
};

ENGINES.light=function(r){
  bubble(r.q);const box=labBox('lightlab'),bench=document.createElement('div');bench.className='lightbench';bench.innerHTML='<div class="lamp"></div><div class="lightbeam"></div><div class="sampleholder">재료</div><div class="lightmeter"><span></span></div>';box.appendChild(bench);let tested=new Set();const row=document.createElement('div');row.className='labrow';box.appendChild(row);
  r.samples.forEach(([name,value])=>{const b=document.createElement('button');b.className='supplybtn';b.textContent=name;b.onclick=()=>{tested.add(name);b.classList.add('used');bench.querySelector('.sampleholder').textContent=name;bench.style.setProperty('--beam-alpha',String(.08+value*.7));bench.querySelector('.lightmeter span').style.height=(value*100)+'%';status.textContent=value>.7?'빛이 많이 통과해!':value>.1?'빛이 조금 통과해!':'빛을 거의 막았어!';if(tested.size===r.samples.length)done.disabled=false};row.appendChild(b)});
  const status=statusEl(box,'재료를 하나씩 손전등 앞에 놓아 보자!'),done=finishButton(box,()=>{if(tested.size===r.samples.length)experimentDone(r.fact)},'빛 기록');done.disabled=true;speak(r.q);
};

ENGINES.signal=function(r){
  bubble(r.q);const box=labBox('signallab'),stage=document.createElement('div');stage.className='signalstage';stage.innerHTML='<button class="signallamp">등불</button><div class="signalpath"></div><button class="signaldrum">북</button>';box.appendChild(stage);const chips=document.createElement('div');chips.className='signalchips';r.seq.forEach(()=>{const s=document.createElement('span');s.textContent='?';chips.appendChild(s)});box.appendChild(chips);let demo=false,input=[];
  const flash=(kind,done)=>{if(kind==='light'){const l=stage.querySelector('.signallamp');l.classList.add('flash');tone(620,.16,.05,'sine');later(()=>{l.classList.remove('flash');if(done)done()},360)}else{const d=stage.querySelector('.signaldrum');d.classList.add('hit');tone(150,.18,.1,'triangle');later(()=>{d.classList.remove('hit');if(done)done()},360)}};
  const play=labButton('▶ 신호 보기·듣기','labbtn');play.onclick=()=>{input=[];[...chips.children].forEach(x=>{x.textContent='?';x.classList.remove('on')});let i=0;const next=()=>{flash(r.seq[i],()=>{i++;if(i<r.seq.length)later(next,250);else{demo=true;status.textContent='이제 같은 순서로 보내 보자!'}})};next()};box.insertBefore(play,chips);
  const enter=kind=>{if(!demo||G.busy)return;flash(kind);const idx=input.length;input.push(kind);chips.children[idx].textContent=kind==='light'?'빛':'소리';chips.children[idx].classList.add('on');if(kind!==r.seq[idx]){retryVoice();input=[];demo=false;status.textContent='순서가 달라. 신호를 다시 보고 시작하자!';return}if(input.length===r.seq.length){status.textContent='친구에게 같은 신호를 보냈어!';done.disabled=false}};
  stage.querySelector('.signallamp').onclick=()=>enter('light');stage.querySelector('.signaldrum').onclick=()=>enter('sound');const status=statusEl(box,'먼저 신호를 보고 들어 보자!'),done=finishButton(box,()=>{if(input.length===r.seq.length)experimentDone(r.fact)},'신호 기록');done.disabled=true;speak(r.q);
};

ENGINES.traits=function(r){
  bubble(r.q);const box=labBox('traitslab'),family=document.createElement('div');family.className='familyrow';const colorHex={갈색:'#a77348',흰색:'#eee9dc',회색:'#8b929c',주황:'#df8b42',검정:'#42444b',노랑:'#e5c454'};
  const mk=(label,traits,child)=>{const c=document.createElement('div');c.className='creature'+(child?' child':'');c.style.setProperty('--fur',colorHex[traits[0]]||'#b9895b');c.textContent=label;family.appendChild(c)};mk('부모 1',r.parent1,false);mk('새끼',r.child,true);mk('부모 2',r.parent2,false);box.appendChild(family);
  const cards=document.createElement('div');cards.className='traitcards';box.appendChild(cards);let revealed=0;['털빛','귀','무늬'].forEach((label,i)=>{const b=document.createElement('button');b.className='traitcard';b.textContent=label+' 펼치기';b.onclick=()=>{if(b.classList.contains('revealed'))return;b.classList.add('revealed');b.textContent=r.parent1[i]+' · '+r.child[i]+' · '+r.parent2[i];revealed++;status.textContent=label+'의 닮은 점과 다른 점을 관찰했어!';if(revealed===3)done.disabled=false};cards.appendChild(b)});
  const status=statusEl(box,'세 가지 생김새 카드를 하나씩 펼쳐 보자!'),done=finishButton(box,()=>{if(revealed===3)experimentDone(r.fact)},'관찰 기록');done.disabled=true;speak(r.q);
};

ENGINES.dam=function(r){
  bubble(r.q);const box=labBox('damlab'),stage=document.createElement('div');stage.className='damstage';stage.innerHTML='<div class="river"></div><div class="damlogs"></div><div class="beavercard">비버</div><div class="waterlevel">물 높이 0</div>';box.appendChild(stage);let logs=0,passed=false;const draw=()=>{const stack=stage.querySelector('.damlogs');stack.innerHTML='';for(let i=0;i<logs;i++){const l=document.createElement('div');l.className='damlog';stack.appendChild(l)}stage.querySelector('.waterlevel').textContent='물 높이 '+logs};
  const row=actionRow(box);simpleButton(row,'나무 더하기',()=>{logs=Math.min(3,logs+1);draw()});simpleButton(row,'나무 빼기',()=>{logs=Math.max(0,logs-1);draw()});const test=simpleButton(row,'물 흘려 시험',()=>{stage.querySelector('.river').style.height='calc('+(6+logs*3.5)+'*var(--u))';passed=logs===r.target;if(passed){status.textContent='목표 물 높이가 되었어!';done.disabled=false}else{retryVoice();status.textContent='물 높이를 보고 나무 수를 다시 바꾸어 보자!'}});
  const status=statusEl(box,'나무 수를 바꾸고 물을 흘려 보자!'),done=finishButton(box,()=>{if(passed)experimentDone(r.fact)},'환경 변화 기록');done.disabled=true;draw();speak(r.q);
};
