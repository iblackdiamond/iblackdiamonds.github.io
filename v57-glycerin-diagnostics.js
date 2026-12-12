/* BLACKDIAMOND V57 Glycerin diagnostics — no kernel operations */
(function(root){
"use strict";
function describe(value){
 if(value===null)return "null";
 if(typeof value==="undefined")return "undefined";
 if(typeof value==="function")return "function "+(value.name||"(anonymous)");
 return typeof value;
}
function validateCallback(name,value){
 if(typeof value!=="function"){
   return {ok:false,code:"CALLBACK_NOT_FUNCTION",name:name,actual:describe(value),
     hint:"Check assignment, import/export, scope, and accidental shadowing before invoking."};
 }
 return {ok:true,code:"CALLBACK_OK",name:name};
}
function runStage(name,fn,log){
 var t=Date.now();
 if(typeof fn!=="function"){
   var invalid=validateCallback(name,fn);
   log(invalid.code+" "+name+" type="+invalid.actual);
   return {name:name,status:"BLOCKED",duration_ms:0,error:invalid};
 }
 try {
   var result=fn();
   if(result&&typeof result.then==="function"){
     log("ASYNC_STAGE_REJECTED "+name+" (diagnostic runner is synchronous)");
     return {name:name,status:"BLOCKED",duration_ms:Date.now()-t};
   }
   log("STAGE_OK "+name);
   return {name:name,status:"PASS",duration_ms:Date.now()-t};
 }catch(err){
   var info={message:String(err&&err.message||err),stack:String(err&&err.stack||"not available")};
   log("STAGE_ERROR "+name+" "+info.message);
   log("STACK "+info.stack);
   return {name:name,status:"FAIL",duration_ms:Date.now()-t,error:info};
 }
}
function replay(log){
 var records=[];
 records.push(runStage("known_good_callback",function(){return true;},log));
 records.push(runStage("reproduce_sr_type_error",undefined,log));
 records.push(runStage("reproduce_shadowing",function(){var sr=128;return sr();},log));
 return records;
}
root.BDGlycerinDiagnostics={version:"57.0",describe:describe,validateCallback:validateCallback,runStage:runStage,replay:replay};
})(typeof window!=="undefined"?window:this);
