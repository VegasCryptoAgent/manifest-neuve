//  Merci-Michel [R]
//  https://www.merci-michel.com/
//  Build 20260401-160804

import{P as o}from"./ProductWrapper.CBQixJAib24d0b8d.js";import{b as a,j as r,o as s,g as t,u as n}from"./vendor.BGeYFsBob24d0b8d.js";import"./app.BJQTJplKb24d0b8d.js";import"./Polaroid.CnFBJzfPb24d0b8d.js";const i={__name:"Bag",props:["room","status"],setup(i){var e;const{$tracking:p}=a;r(()=>{p.trackPageView("bags-campaign:salon","bags-campaign:salon:bags")});const{$baluchon:d}=a,l=i,c=a.$l(`${null==(e=null==l?void 0:l.room)?void 0:e.id}.bag`),u=d.get("interaction-bag-salon").map(o=>({url:o.value.url,sku:o.id.split("/").pop()}));function m(){a.$game.completeAction(l.room.id,"bag")}return(a,r)=>(s(),t(o,{id:"wander-carousel",data:n(c),pictures:n(u),room:i.room,"baluchon-source":"interaction-bag-salon",onCompletedAction:m},null,8,["data","pictures","room"]))}};export{i as default};
