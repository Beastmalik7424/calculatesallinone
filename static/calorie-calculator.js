(function (root) {
"use strict";
var LB_TO_KG=0.45359237, IN_TO_CM=2.54;
var ACTIVITY_PRESETS=Object.freeze([
 Object.freeze({id:"sedentary",label:"Sedentary",multiplier:1.2,description:"Mostly seated work and little planned movement.",version:"1.0",source:"Application-defined consumer activity preset; not from the original Mifflin–St Jeor paper or FAO/WHO/UNU PAL categories.",limitations:"Approximate heuristic, not individually validated; actual activity and energy needs vary."}),
 Object.freeze({id:"light",label:"Light activity",multiplier:1.375,description:"Some walking or light exercise, with mostly light daily movement.",version:"1.0",source:"Application-defined consumer activity preset; not from the original Mifflin–St Jeor paper or FAO/WHO/UNU PAL categories.",limitations:"Approximate heuristic, not individually validated; actual activity and energy needs vary."}),
 Object.freeze({id:"moderate",label:"Moderate activity",multiplier:1.55,description:"Regular moderate exercise and a generally active daily routine.",version:"1.0",source:"Application-defined consumer activity preset; not from the original Mifflin–St Jeor paper or FAO/WHO/UNU PAL categories.",limitations:"Approximate heuristic, not individually validated; actual activity and energy needs vary."}),
 Object.freeze({id:"very_active",label:"Very active",multiplier:1.725,description:"Frequent hard exercise or a physically demanding job.",version:"1.0",source:"Application-defined consumer activity preset; not from the original Mifflin–St Jeor paper or FAO/WHO/UNU PAL categories.",limitations:"Approximate heuristic, not individually validated; actual activity and energy needs vary."}),
 Object.freeze({id:"extra_active",label:"Extra active",multiplier:1.9,description:"Very demanding daily physical work or training.",version:"1.0",source:"Application-defined consumer activity preset; not from the original Mifflin–St Jeor paper or FAO/WHO/UNU PAL categories.",limitations:"Approximate heuristic, not individually validated; actual activity and energy needs vary."})
]);
function number(value,label){if(value===null||value===undefined||(typeof value==="string"&&value.trim()===""))throw new Error("Enter "+label+".");var n=typeof value==="number"?value:Number(value);if(!Number.isFinite(n))throw new Error("Enter a valid finite number for "+label+".");return n;}
function calculateMaintenanceCalories(input){
 input=input||{};var age=number(input.age,"age");
 if(!Number.isInteger(age))throw new Error("Age must be a whole number of years.");
 if(age<18)throw new Error("This calculator is for adults aged 18 or older.");
 if(age>120)throw new Error("Enter an age from 18 to 120 years.");
 var formula=input.formula||"mifflin";
 if(!["mifflin","harris-benedict","katch-mcardle"].includes(formula))throw new Error("Choose one of the supported calorie formulas.");
 var coefficient=input.coefficient;
 if(formula!=="katch-mcardle"&&coefficient!=="male"&&coefficient!=="female")throw new Error("Choose the published male or female equation coefficient.");
 if(input.weightUnit!=="kg"&&input.weightUnit!=="lb")throw new Error("Choose a supported weight unit (kg or lb).");
 var weight=number(input.weight,"weight"),weightKg=input.weightUnit==="lb"?weight*LB_TO_KG:weight;
 if(!Number.isFinite(weightKg)||weightKg<20||weightKg>500)throw new Error("Enter a weight that converts to 20–500 kg. This broad input guardrail catches likely entry errors; it is not a clinical range.");
 var heightCm=null;
 if(formula!=="katch-mcardle"){
  if(input.heightUnit==="cm")heightCm=number(input.heightCm,"height in centimetres");
  else if(input.heightUnit==="ft-in"){var feet=number(input.heightFeet,"height in feet"),inches=number(input.heightInches,"remaining height in inches");if(!Number.isInteger(feet)||feet<3||feet>8)throw new Error("Enter a whole number of feet from 3 to 8.");if(inches<0||inches>=12)throw new Error("Remaining inches must be at least 0 and less than 12.");heightCm=(feet*12+inches)*IN_TO_CM;}
  else throw new Error("Choose a supported height unit (cm or feet and inches).");
  if(!Number.isFinite(heightCm)||heightCm<100||heightCm>250)throw new Error("Enter a height that converts to 100–250 cm. This broad input guardrail catches likely entry errors; it is not a clinical range.");
 }
 var activity=ACTIVITY_PRESETS.find(function(x){return x.id===input.activityId;});if(!activity)throw new Error("Choose one of the listed activity assumptions.");
 var resting,equation,sourceUrl,sourceLabel,formulaWorking,leanMassKg=null,bodyFatPercent=null;
 if(formula==="mifflin"){
  resting=coefficient==="male"?(10*weightKg)+(6.25*heightCm)-(5*age)+5:(10*weightKg)+(6.25*heightCm)-(5*age)-161;
  equation="Mifflin–St Jeor (1990)";sourceUrl="https://pubmed.ncbi.nlm.nih.gov/2305711/";sourceLabel="Mifflin–St Jeor original paper (PubMed)";
  formulaWorking="10 × "+formatEquationKcal(weightKg)+" + 6.25 × "+formatEquationKcal(heightCm)+" − 5 × "+age+(coefficient==="male"?" + 5":" − 161");
 }else if(formula==="harris-benedict"){
  resting=coefficient==="male"?88.362+13.397*weightKg+4.799*heightCm-5.677*age:447.593+9.247*weightKg+3.098*heightCm-4.330*age;
  equation="Revised Harris–Benedict (1984)";sourceUrl="https://pubmed.ncbi.nlm.nih.gov/6741850/";sourceLabel="Roza and Shizgal revised Harris–Benedict paper (PubMed)";
  formulaWorking=coefficient==="male"?"88.362 + 13.397 × "+formatEquationKcal(weightKg)+" + 4.799 × "+formatEquationKcal(heightCm)+" − 5.677 × "+age:"447.593 + 9.247 × "+formatEquationKcal(weightKg)+" + 3.098 × "+formatEquationKcal(heightCm)+" − 4.330 × "+age;
 }else{
  bodyFatPercent=number(input.bodyFatPercent,"body-fat percentage");if(bodyFatPercent<3||bodyFatPercent>70)throw new Error("Enter a body-fat percentage from 3 to 70. This broad input guardrail is not a clinical range.");
  leanMassKg=weightKg*(1-bodyFatPercent/100);resting=370+21.6*leanMassKg;equation="Katch–McArdle";
  sourceUrl="https://pmc.ncbi.nlm.nih.gov/articles/PMC5477436/";sourceLabel="Peer-reviewed Katch–McArdle equation comparison";
  formulaWorking="370 + 21.6 × "+formatEquationKcal(leanMassKg)+" kg fat-free mass";
 }
 var maintenance=resting*activity.multiplier;if(!Number.isFinite(resting)||!Number.isFinite(maintenance)||resting<=0||maintenance<=0)throw new Error("These entries do not produce a usable estimate. Check the values and units.");
 return Object.freeze({age:age,weightKg:weightKg,heightCm:heightCm,coefficient:coefficient||null,formula:formula,equation:equation,formulaWorking:formulaWorking,sourceUrl:sourceUrl,sourceLabel:sourceLabel,leanMassKg:leanMassKg,bodyFatPercent:bodyFatPercent,restingKcalPerDay:resting,maintenanceKcalPerDay:maintenance,activity:activity,outsideOriginalStudyAgeRange:formula==="mifflin"&&(age<19||age>78)});
}
function formatEquationKcal(value){return new Intl.NumberFormat("en-US",{minimumFractionDigits:2,maximumFractionDigits:2}).format(value);}
function formatKcal(value){var scale=Math.max(1,Math.abs(value));var rounded=Math.round((value+Number.EPSILON*scale*8)*10)/10;return new Intl.NumberFormat("en-US",{minimumFractionDigits:1,maximumFractionDigits:1}).format(rounded);}
var api=Object.freeze({LB_TO_KG:LB_TO_KG,IN_TO_CM:IN_TO_CM,ACTIVITY_PRESETS:ACTIVITY_PRESETS,calculateMaintenanceCalories:calculateMaintenanceCalories,formatKcal:formatKcal,formatEquationKcal:formatEquationKcal});
if(typeof module!=="undefined"&&module.exports)module.exports=api;root.CalorieCalculator=api;
function initialize(doc){
 var rootNode=doc.getElementById("calorie-form");if(!rootNode)return;var byId=function(id){return doc.getElementById(id);};
 var unit=byId("cal-height-unit"),metric=byId("cal-height-metric"),imperial=byId("cal-height-imperial"),cm=byId("cal-height-cm"),ft=byId("cal-height-ft"),inch=byId("cal-height-in"),heightLabel=byId("cal-height-label");
 var error=byId("calorie-error"),result=byId("calorie-result"),coefficient=byId("cal-coefficient"),bodyFatField=byId("cal-body-fat-field"),bodyFatInput=byId("cal-body-fat"),heightField=byId("cal-height-field");
 function clear(){error.textContent="";result.hidden=true;result.replaceChildren();}
 function selectedProfile(){var v=coefficient.value;if(v==="mifflin-male")return{formula:"mifflin",coefficient:"male"};if(v==="mifflin-female")return{formula:"mifflin",coefficient:"female"};if(v==="harris-benedict-male")return{formula:"harris-benedict",coefficient:"male"};if(v==="harris-benedict-female")return{formula:"harris-benedict",coefficient:"female"};if(v==="katch-mcardle")return{formula:"katch-mcardle",coefficient:null};return{formula:"mifflin",coefficient:null};}
 function updateHeight(){var katch=coefficient.value==="katch-mcardle",imp=unit.value==="ft-in";heightField.hidden=katch;unit.disabled=katch;metric.hidden=imp||katch;imperial.hidden=!imp||katch;metric.style.display=imp||katch?"none":"block";imperial.style.display=imp&&!katch?"grid":"none";heightLabel.textContent=imp?"Height (ft / in)":"Height (cm)";heightLabel.htmlFor=imp?"cal-height-ft":"cal-height-cm";cm.disabled=imp||katch;ft.disabled=!imp||katch;inch.disabled=!imp||katch;clear();}
 function updateProfile(){var katch=selectedProfile().formula==="katch-mcardle";bodyFatField.hidden=!katch;bodyFatInput.disabled=!katch;bodyFatInput.required=katch;if(!katch)bodyFatInput.value="";if(katch){cm.value="";ft.value="";inch.value="";}updateHeight();}
 function add(tag,cls,value){var el=doc.createElement(tag);if(cls)el.className=cls;el.textContent=value;result.appendChild(el);}
 function calculate(){
  clear();try{
   var p=selectedProfile(),x=calculateMaintenanceCalories({age:byId("cal-age").value,weight:byId("cal-weight").value,weightUnit:byId("cal-weight-unit").value,heightUnit:unit.value,heightCm:cm.value,heightFeet:ft.value,heightInches:inch.value,coefficient:p.coefficient,formula:p.formula,bodyFatPercent:bodyFatInput.value,activityId:byId("cal-activity").value});
   add("h3","text-lg font-semibold","Your estimated daily energy");add("p","mt-1 text-sm","Equation: "+x.equation+".");add("p","mt-2","Estimated resting energy expenditure (REE): "+formatKcal(x.restingKcalPerDay)+" kcal/day.");add("p","mt-1 text-xl font-bold","Estimated maintenance calories: "+formatKcal(x.maintenanceKcalPerDay)+" kcal/day.");
   add("p","mt-2 text-sm","Formula working: "+x.formulaWorking+" = "+formatEquationKcal(x.restingKcalPerDay)+" kcal/day.");add("p","mt-2","Maintenance calculation: "+formatEquationKcal(x.restingKcalPerDay)+" × "+x.activity.multiplier+" activity factor = "+formatKcal(x.maintenanceKcalPerDay)+" kcal/day.");add("p","mt-2 text-sm","Activity assumption: "+x.activity.label+". "+x.activity.description);
   if(x.formula==="katch-mcardle")add("p","mt-2 text-sm","Estimated fat-free mass: "+formatEquationKcal(x.leanMassKg)+" kg from "+formatEquationKcal(x.weightKg)+" kg body weight and "+formatEquationKcal(x.bodyFatPercent)+"% body fat. Age and height are not part of this equation. The estimate depends on the accuracy of the body-fat measurement.");
   if(x.formula==="harris-benedict")add("p","mt-2 text-sm","The 1984 revision reported about 14% precision for normally nourished subjects and was found unreliable in malnourished patients. It is a population estimate, not a measured requirement.");
   if(x.outsideOriginalStudyAgeRange)add("p","mt-2 text-sm","Age-range note: the original Mifflin–St Jeor study sample was 19–78 years. Your entered age is outside that original sample range, so this result has an additional evidence limitation.");
   add("p","mt-2 text-sm","Activity assumption version: "+x.activity.version+". "+x.activity.limitations);
   var source=doc.createElement("p");source.className="mt-2 text-sm";source.appendChild(doc.createTextNode("Equation source: "));var link=doc.createElement("a");link.href=x.sourceUrl;link.target="_blank";link.rel="noopener noreferrer";link.textContent=x.sourceLabel;source.appendChild(link);result.appendChild(source);
   add("p","mt-2 text-sm","This is a population-equation estimate, not a measured metabolic rate or a personalized medical prescription.");result.hidden=false;
  }catch(e){error.textContent=e&&e.message?e.message:"The estimate could not be calculated. Check the entries and try again.";}
 }
 unit.addEventListener("change",updateHeight);coefficient.addEventListener("change",updateProfile);
 rootNode.querySelectorAll("input, select").forEach(function(c){c.addEventListener("input",clear);c.addEventListener("change",clear);});
 byId("cal-calculate").addEventListener("click",calculate);
 byId("cal-reset").addEventListener("click",function(){["cal-age","cal-weight","cal-height-cm","cal-height-ft","cal-height-in","cal-body-fat"].forEach(function(id){byId(id).value="";});byId("cal-weight-unit").value="kg";unit.value="cm";byId("cal-coefficient").value="";byId("cal-activity").value="";updateProfile();clear();byId("cal-age").focus();});
 rootNode.addEventListener("keydown",function(e){if(e.key==="Enter"&&e.target&&e.target.tagName==="INPUT"){e.preventDefault();calculate();}});updateProfile();
}
if(typeof document!=="undefined")initialize(document);
})(typeof globalThis!=="undefined"?globalThis:this);
