const $ = (id) => document.getElementById(id);
document.querySelectorAll(".tab").forEach((button) => {
  button.addEventListener("click", () => {
    document.querySelectorAll(".tab").forEach((b) => b.classList.toggle("active", b === button));
    document.querySelectorAll(".panel").forEach((p) => p.classList.toggle("active", p.id === button.dataset.tab));
  });
});
function tokenize(source) {
  const tokens = source.match(/\d*\.?\d+(?:e[+-]?\d+)?|[()+\-*/^]/gi);
  if (!tokens || tokens.join("") !== source.replace(/\s+/g, "")) throw new Error("Use numbers and + − × ÷ ^ ( ) only.");
  return tokens;
}
function evaluate(source) {
  const t = tokenize(source); let i = 0;
  function primary() {
    const token = t[i++];
    if (token === "+" || token === "-") return (token === "-" ? -1 : 1) * primary();
    if (token === "(") { const value = addSub(); if (t[i++] !== ")") throw new Error("Check your brackets."); return value; }
    const n = Number(token);
    if (!Number.isFinite(n)) throw new Error("Enter a valid number.");
    return n;
  }
  function power() { let value = primary(); if (t[i] === "^") { i++; value = value ** power(); } return value; }
  function mulDiv() { let value = power(); while (t[i] === "*" || t[i] === "/") { const op=t[i++], rhs=power(); if(op==="/" && rhs===0) throw new Error("Cannot divide by zero."); value=op==="*" ? value*rhs : value/rhs; } return value; }
  function addSub() { let value=mulDiv(); while(t[i] === "+" || t[i] === "-") { const op=t[i++], rhs=mulDiv(); value=op==="+" ? value+rhs : value-rhs; } return value; }
  const result = addSub();
  if (i !== t.length || !Number.isFinite(result)) throw new Error("Check the expression.");
  return result;
}
function format(n) { return new Intl.NumberFormat(undefined,{maximumFractionDigits:10}).format(n); }
$("keypad").addEventListener("click", (e) => { const key=e.target.closest("[data-key]"); if(!key)return; const input=$("expression"); input.value+=key.dataset.key; input.focus(); });
$("clear").addEventListener("click", () => { $("expression").value=""; $("basic-result").textContent="Cleared."; });
$("backspace").addEventListener("click", () => { $("expression").value=$("expression").value.slice(0,-1); });
$("calculate").addEventListener("click", () => { try { $("basic-result").textContent="= "+format(evaluate($("expression").value)); } catch(err) { $("basic-result").textContent=err.message; } });
$("expression").addEventListener("keydown", (e) => { if(e.key==="Enter") $("calculate").click(); });
$("percent-calc").addEventListener("click", () => { const p=Number($("percent-value").value),n=Number($("percent-base").value); if($("percent-value").value===""||$("percent-base").value===""){ $("percent-result").textContent="Enter both values."; return; } $("percent-result").textContent=format(p)+"% of "+format(n)+" = "+format(p/100*n); });
$("change-calc").addEventListener("click", () => { const a=Number($("change-from").value),b=Number($("change-to").value); if($("change-from").value===""||$("change-to").value===""){ $("change-result").textContent="Enter both values."; return; } if(a===0){ $("change-result").textContent="Percentage change is undefined when the original value is zero."; return; } const c=(b-a)/Math.abs(a)*100; $("change-result").textContent=(c>0?"Increase: ":c<0?"Decrease: ":"No change: ")+format(Math.abs(c))+"%"; });
const units={length:{m:1,km:1000,cm:.01,mm:.001,mi:1609.344,yd:.9144,ft:.3048,in:.0254},mass:{kg:1,g:.001,mg:.000001,lb:.45359237,oz:.028349523125,tonne:1000},temperature:{C:"C",F:"F",K:"K"}};
const labels={m:"Meters (m)",km:"Kilometers (km)",cm:"Centimeters (cm)",mm:"Millimeters (mm)",mi:"Miles (mi)",yd:"Yards (yd)",ft:"Feet (ft)",in:"Inches (in)",kg:"Kilograms (kg)",g:"Grams (g)",mg:"Milligrams (mg)",lb:"Pounds (lb)",oz:"Ounces (oz)",tonne:"Metric tonnes",C:"Celsius (°C)",F:"Fahrenheit (°F)",K:"Kelvin (K)"};
function fillUnits(){const type=$("category").value,keys=Object.keys(units[type]);["from-unit","to-unit"].forEach((id,idx)=>{const s=$(id),old=s.value;s.innerHTML="";keys.forEach(k=>{const o=document.createElement("option");o.value=k;o.textContent=labels[k];s.append(o);});s.value=keys.includes(old)?old:keys[idx===0?0:1]||keys[0];});}
$("category").addEventListener("change",fillUnits);fillUnits();
$("convert-calc").addEventListener("click",()=>{const raw=$("convert-value").value,type=$("category").value,from=$("from-unit").value,to=$("to-unit").value;if(raw===""){ $("convert-result").textContent="Enter a value to convert.";return;}const v=Number(raw);let out;if(type==="temperature"){const c=from==="C"?v:from==="F"?(v-32)*5/9:v-273.15;out=to==="C"?c:to==="F"?c*9/5+32:c+273.15;}else out=v*units[type][from]/units[type][to];$("convert-result").textContent=format(v)+" "+from+" = "+format(out)+" "+to;});
