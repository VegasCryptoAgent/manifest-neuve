//  Merci-Michel [R]
//  https://www.merci-michel.com/
//  Build 20260401-160804

import{_ as a,b as r,e as o,o as t,c as e,a as s,I as i}from"./vendor.BGeYFsBob24d0b8d.js";const l={class:"polaroid__mask"},n=["src"],d={class:"polaroid__image"},p=["src"],u=a({__name:"Polaroid",props:{picture:{type:String,required:!0},backgroundColor:{type:String,default:"transparent"},rotation:{type:Number,default:0},maskIndex:{type:Number,default:1}},setup(a){const{$baluchon:u}=r,c=a,m=o(()=>u.get(`interaction-phone/polaroid-mask-${c.maskIndex}`).url);return(r,o)=>(t(),e("div",{class:"polaroid",style:i({transform:a.rotation?`rotate(${a.rotation}deg)`:void 0,"--polaroid-bg":a.backgroundColor})},[s("figure",l,[s("img",{src:m.value,alt:""},null,8,n)]),s("figure",d,[s("img",{src:a.picture,alt:""},null,8,p)])],4))}},[["__scopeId","data-v-80a35399"]]);export{u as P};
