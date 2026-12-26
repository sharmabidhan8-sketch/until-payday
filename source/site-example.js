/* the example (?example): made-up numbers to look around with */
if(DEMO){function exampleData(){const tx=[],p=(ago,amt,cat,card,note)=>tx.push({id:'t'+tx.length,date:add(T0,-ago),amt,cat,card,note});
  p(0,86.4,'food','a','Weekly shop');p(0,42,'eat','a','Dinner');p(0,18.5,'taxi','t','Ride to the station');p(3,210,'bill','a','Electricity');
  const m=[[14.5,'eat','Lunch'],[6.2,'bus','Bus fare'],[72.3,'food','Groceries'],[24,'fun','Cinema'],[38.9,'shop','T-shirt'],[11,'eat','Coffee and cake'],[27.6,'health','Pharmacy'],[54.1,'food','Groceries'],[9.4,'bus','Train'],[33,'eat','Takeaway']];
  for(let i=1;i<175;i++){if(i===4||i%9===6)continue;const a=m[i*7%10],b=m[(i*3+4)%10];p(i,a[0],a[1],'a',a[2]);if(i%2&&a[1]!==b[1])p(i,b[0],b[1],'a',b[2]);if(i%14===10)p(i,390,'bill','a','Rent share')}
  p(47,412,'fly','t','Return flights');p(41,365,'stay','t','Hotel, 3 nights');p(40,58,'tour','t','Boat tour');p(40,46,'tfood','t','Harbour lunch');p(39,31,'taxi','t','Airport taxi');p(6,64,'tour','t','Museum passes');
  return{cur:'AUD',pay:{amt:3200,every:14,next:add(T0,6)},bills:640,warn:80,auto:true,cool:10,lim:{day:160,week:700,month:2600,travel:500},cats:cats0(1),tx,
  cards:[{id:'a',name:'CommBank',last:'4417',type:'everyday',bal:1690,lim:2400,col:'#ffcc00',pat:'sun',cats:['food','eat','bus','bill','shop','health','fun','other']},{id:'t',name:'Travel',last:'0932',type:'travel',bal:540,lim:600,col:'#12b5cb',pat:'rings',cats:['fly','stay','taxi','tour','tfood']},{id:'s',name:'Savings',last:'7781',type:'saving',bal:8200,lim:0,col:'#e9edf5',pat:'waves',cats:[]}],
  goals:[{id:'g',name:'10K in 2 weeks',target:10000,saved:8200,from:7600,start:add(T0,-4),due:add(T0,10),card:'s',hold:true}],
  locks:[{id:'l',on:'cat:shop',until:Date.now()+26*HR,ask:0}],look:{...LOOK}}}
  if(!site.all().main){const{tx,...main}=exampleData(),o={main};tx.forEach(t=>(o['tx-'+t.date.slice(0,7)]??={list:[]}).list.push(t));site.put(o)}
  $('egt').textContent='This is an example with made-up numbers.';const b=$('eg').querySelector('button');b.dataset.do='mine';b.textContent='Use my own';DO.mine=()=>{location.href='./'};
  ['b-tell','b-inst','b-save','b-wipe'].forEach(k=>$(k).parentNode.classList.add('exm'))}
