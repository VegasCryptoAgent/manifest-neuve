//  Merci-Michel [R]
//  https://www.merci-michel.com/
//  Build 20260401-160804

import{N as e,O as t,o as r,c as n,a,i as s}from"./vendor.BGeYFsBob24d0b8d.js";const i={class:"action-enter"},l={class:"action-enter__picture"},o=["src"],c={class:"action-enter__paper"},u=["src"],p={__name:"ActionEnter",props:{pictureIntro:{type:String,default:null}},setup(p){const{toggleEnterClass:d,toggleLeaveClass:g}=e({useVisibilityHidden:!1,useDisplayNone:!1,duration:{enter:1500,leave:2e3}});return t({*onEnter(){yield d()},*onLeave(){yield g()}}),(e,t)=>{var d;return r(),n("div",i,[a("div",l,[p.pictureIntro?(r(),n("img",{key:0,src:p.pictureIntro,alt:""},null,8,o)):s("",!0)]),a("div",c,[a("img",{src:null==(d=e.$baluchon.get("img/transition-paper"))?void 0:d.url,alt:""},null,8,u)])])}}};export{p as default};
