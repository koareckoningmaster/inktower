// loads the TOPIK app's data files into one object (read only)
const fs=require('fs'),vm=require('vm'),path=require('path');
const R='/home/claude/koareckoningmaster/topik/';
const ctx={window:{},console,Math,JSON,Date,Object,Array,String,RegExp,Set,Map,Number,isNaN,parseInt,parseFloat,setTimeout(){},document:{addEventListener(){},querySelector(){return null},querySelectorAll(){return[]},getElementById(){return null},createElement(){return{style:{},setAttribute(){},appendChild(){}}},documentElement:{style:{},classList:{add(){},remove(){}}},body:{}},localStorage:{getItem(){return null},setItem(){},removeItem(){}}};
ctx.window.window=ctx.window;ctx.self=ctx.window;ctx.globalThis=ctx;ctx.window.localStorage=ctx.localStorage;ctx.window.document=ctx.document;
vm.createContext(ctx);
module.exports=(files)=>{for(const f of files){try{vm.runInContext('with(window){'+fs.readFileSync(R+f,'utf8')+'\n}',ctx,{filename:f,timeout:60000})}catch(e){console.error('!!',f,e.message.slice(0,200))}}return ctx.window};
module.exports.R=R;
