//  Merci-Michel [R]
//  https://www.merci-michel.com/
//  Build 20260401-160804

import{P as o}from"./ProductWrapper.CBQixJAib24d0b8d.js";import{b as a,j as r,o as s,g as t,u as p}from"./vendor.BGeYFsBob24d0b8d.js";import"./app.BJQTJplKb24d0b8d.js";import"./Polaroid.CnFBJzfPb24d0b8d.js";const i={__name:"Bag",props:["room","status"],setup(i){var e;const{$baluchon:d,$tracking:n}=a,c=i,u=a.$l(`${null==(e=null==c?void 0:c.room)?void 0:e.id}.bag`),m=d.get("interaction-bag-workshop").map(o=>({url:o.value.url,sku:o.id.split("/").pop()}));function b(){a.$game.completeAction(c.room.id,"bag")}return r(()=>{n.trackPageView("bags-campaign:workshop","bags-campaign:workshop:bags")}),(a,r)=>(s(),t(o,{id:"arcadie-carrousel",data:p(u),pictures:p(m),room:i.room,"baluchon-source":"interaction-bag-workshop",onCompletedAction:b},null,8,["data","pictures","room"]))}};export{i as default};
