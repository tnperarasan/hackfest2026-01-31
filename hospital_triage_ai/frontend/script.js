function openModal(){ modal.style.display="block" }
function closeModal(){ modal.style.display="none" }

function register(){
 fetch("http://127.0.0.1:5000/register",{
  method:"POST",
  headers:{"Content-Type":"application/json"},
  body:JSON.stringify({
   name:name.value,
   age:Number(age.value),
   gender:gender.value,
   symptoms:symptoms.value,
   vitals:{
    heart_rate:Number(hr.value),
    temperature:Number(temp.value),
    oxygen:Number(oxy.value)
   }
  })
 }).then(()=>{ closeModal(); loadQueue(); })
}

function loadQueue(){
 fetch("http://127.0.0.1:5000/queue")
 .then(r=>r.json())
 .then(d=>{
  total.innerText=d.total
  critical.innerText=d.critical
  avg.innerText=d.avg_wait
  queue.innerHTML=""
  d.patients.forEach(p=>{
   queue.innerHTML+=`
   <div class="card ${p.risk}">
    <b>${p.name}</b> (${p.age} yrs · ${p.gender})<br>
    ${p.symptoms}<br>
    ❤️ ${p.heart_rate} bpm | 🫁 ${p.oxygen}% 
    <span>${p.risk} (${p.risk_score})</span>
   </div>`
  })
 })
}

loadQueue()
