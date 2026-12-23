import {StreamLanguage} from "@codemirror/language"
import {go} from "@codemirror/legacy-modes/mode/go"
import {csharp} from "@codemirror/legacy-modes/mode/clike"
import {createIcons,SquareCode,FlaskConical,Route,CodeXml,ListChecks,LayoutDashboard,Bookmark,NotebookPen,Files,Award,Info,Menu,SunMoon,ArrowRight,Search,PanelsTopLeft,Database,FolderLock,Layers,Braces,Boxes,Clock,ChevronRight} from 'lucide'
import {basicSetup, EditorView} from "codemirror"
import {EditorState,Compartment} from "@codemirror/state"
import {python} from "@codemirror/lang-python"
import {javascript} from "@codemirror/lang-javascript"
import {php} from "@codemirror/lang-php"
import {java} from "@codemirror/lang-java"
import {oneDark} from "@codemirror/theme-one-dark"
import {MergeView} from "@codemirror/merge"

createIcons({icons:{SquareCode,FlaskConical,Route,CodeXml,ListChecks,LayoutDashboard,Bookmark,NotebookPen,Files,Award,Info,Menu,SunMoon,ArrowRight,Search,PanelsTopLeft,Database,FolderLock,Layers,Braces,Boxes,Clock,ChevronRight}})
const el=id=>document.getElementById(id)
const body=document.body
document.querySelector('nav a[href="'+(location.pathname.startsWith('/labs/')?'/':location.pathname)+'"]')?.setAttribute("aria-current","page")
body.classList.toggle("compact",localStorage.nav==="collapsed")
el("menu").onclick=()=>{
 if(matchMedia("(max-width:1100px)").matches)body.classList.toggle("open")
 else localStorage.nav=body.classList.toggle("compact")?"collapsed":"expanded"
}
document.addEventListener("keydown",e=>{
 if(e.key==="Escape")body.classList.remove("open")
 if(e.key==="/"&&!e.target.closest("input,textarea,select,[contenteditable]")){
  e.preventDefault()
  document.querySelector(".global input").focus()
 }
})
body.classList.toggle("dark",localStorage.theme==="dark")
el("theme").onclick=()=>{
 localStorage.theme=body.classList.toggle("dark")?"dark":"light"
 document.dispatchEvent(new Event("theme"))
}
if(el("print")) el("print").onclick=()=>window.print()
for(const button of document.querySelectorAll(".copy")) button.onclick=async()=>{
 try{await navigator.clipboard.writeText(button.previousElementSibling.textContent);button.textContent="Copied"}
 catch{button.textContent="Select code to copy manually"}
}
if(el("query")){
 const filter=()=>{
  let count=0
  for(const row of document.querySelectorAll("article")){
   row.hidden=!row.dataset.text.toLowerCase().includes(el("query").value.trim().toLowerCase())||["language","level","mode","framework","topic"].some(k=>el(k)?.value&&el(k).value!==row.dataset[k])
   if(!row.hidden)count++
  }
  el("count").textContent=count
  el("empty").hidden=!!count
 }
 for(const key of ["query","language","level","mode","framework","topic"])if(el(key))el(key).oninput=filter
}
if(el("code")){
 const sources=JSON.parse(el("sources").textContent), docs={...sources,...JSON.parse(el("changes").textContent)}
 const language={Go:()=>StreamLanguage.define(go),"C#":()=>StreamLanguage.define(csharp),Python:python,Java:java,JavaScript:javascript,TypeScript:()=>javascript({typescript:true}),PHP:()=>php({plain:true})}[el("code").dataset.lang]
 const mode=new Compartment(),theme=new Compartment()
 let editing=false,file=Object.keys(docs)[0],size=14,merge
 const palette=()=>body.classList.contains("dark")?oneDark:[]
 const lock=()=>[EditorState.readOnly.of(!editing),EditorView.editable.of(editing)]
 const syntax=language?language():[]
 const state=()=>EditorState.create({doc:docs[file],extensions:[basicSetup,syntax,theme.of(palette()),mode.of(lock()),EditorView.lineWrapping,EditorView.contentAttributes.of({"aria-label":"Source code",tabindex:"0"})]})
 const view=new EditorView({state:state(),parent:el("code")})
 const closeDiff=()=>{merge?.destroy();merge=null;el("code").hidden=false}
 function open(name){
  closeDiff()
  docs[file]=view.state.doc.toString()
  file=name
  view.setState(state())
  for(const tab of el("tabs").children)tab.setAttribute("aria-pressed",String(tab.textContent===file))
 }
 for(const name of Object.keys(sources)){
  const tab=document.createElement("button")
  tab.textContent=name
  tab.onclick=()=>open(name)
  el("tabs").append(tab)
 }
 open(file)
 document.addEventListener("theme",()=>{closeDiff();view.dispatch({effects:theme.reconfigure(palette())})})
 el("edit").onclick=()=>{
  closeDiff()
  editing=!editing
  view.dispatch({effects:mode.reconfigure(lock())})
  el("edit").textContent=editing?"Read only":"Edit"
  view.focus()
 }
 el("diff").onclick=()=>{
  if(merge)return closeDiff()
  el("code").hidden=true
  const extensions=[syntax,palette(),EditorState.readOnly.of(true),EditorView.editable.of(false),EditorView.lineWrapping]
  merge=new MergeView({parent:el("compare"),a:{doc:sources[file],extensions},b:{doc:view.state.doc.toString(),extensions}})
 }
 el("reset").onclick=()=>{if(confirm("Discard edits in this file?")){closeDiff();view.dispatch({changes:{from:0,to:view.state.doc.length,insert:sources[file]}})}}
 for(const [key,n] of [["plus",1],["minus",-1]]) el(key).onclick=()=>{
  size=Math.min(24,Math.max(11,size+n))
  el("code").style.fontSize=size+"px"
  view.requestMeasure()
 }
 const range=()=>{
   const {from,to}=view.state.selection.main,doc=view.state.doc
   return {file,start:doc.lineAt(from).number,end:doc.lineAt(Math.max(from,to-1)).number}
 }
 const addObservation=()=>{
   const total=el("id_obs-TOTAL_FORMS"), index=Number(total.value)
   if(index>=8)return alert("Eight observations per submission.")
   const clone=el("observation-template").content.cloneNode(true)
   for(const node of clone.querySelectorAll("[name], [id], [for]")){
     for(const attr of ["name","id","for"])if(node.hasAttribute(attr))
       node.setAttribute(attr,node.getAttribute(attr).replaceAll("__prefix__",String(index)))
   }
   const location=range()
   const original=sources[file].split("\n").length
   if(docs[file]!==sources[file]||view.state.doc.toString()!==sources[file]){
     if(!confirm("Observations cite original lines. Check the range against the original before submitting."))return
   }
   el("observations").append(clone)
   total.value=index+1
   for(const [key,value] of Object.entries(location))el("id_obs-"+index+"-"+key).value=key==="file"?value:Math.min(value,original)
   el("id_obs-"+index+"-title").focus()
 }
 el("observe").onclick=addObservation
 document.addEventListener("keydown",e=>{
   if(e.altKey&&e.key.toLowerCase()==="o"){e.preventDefault();el("observe").click()}
 })
 el("discard").onclick=()=>{
   if(!confirm("Reset every source file? Your notes and review fields will stay."))return
   closeDiff()
   Object.assign(docs,sources)
   view.setState(state())
   search()
 }
 function search(){
   const query=el("findAll").value.toLowerCase()
   docs[file]=view.state.doc.toString()
   const target=el("matches")
   target.replaceChildren()
   function match(name,line,label){
     if(target.childElementCount>=50)return
     const link=document.createElement("button")
     link.textContent=label
     link.onclick=()=>{
       open(name)
       const doc=view.state.doc
       const l=doc.line(Math.min(doc.lines,line))
       view.dispatch({selection:{anchor:l.from,head:l.to},scrollIntoView:true})
       view.focus()
     }
     target.append(link)
   }
   for(const [name,source] of Object.entries(docs)){
     if(name.toLowerCase().includes(query))match(name,1,name)
     if(query)source.split("\n").forEach((text,i)=>{
       if(text.toLowerCase().includes(query))match(name,i+1,name+" · "+(i+1)+"  "+text.trim())
     })
   }
   if(!target.childElementCount)target.textContent="No matching files or lines"
 }
 el("findAll").oninput=search
 search()
 el("annotate").onclick=()=>{
  const {from,to}=view.state.selection.main,doc=view.state.doc
  if(el("id_source_file")){
   el("id_source_file").value=file
   el("id_source_line").value=doc.lineAt(from).number
  }
  el("id_evidence").value=file+" L"+doc.lineAt(from).number+"–"+doc.lineAt(Math.max(from,to-1)).number
  el("id_rationale").focus()
 }
 el("review").onsubmit=(event)=>{
  docs[file]=view.state.doc.toString()
  const changes=JSON.stringify(Object.fromEntries(Object.entries(docs).filter(([name,v])=>sources[name]!==v)))
  if(changes.length>50000){event.preventDefault();alert("Keep edits below 50,000 characters.");return}
  el("id_proposal").value=changes
 }
 for(const id of ["note","hint"]) el(id).onsubmit=async event=>{
  event.preventDefault()
  const form=event.target
  const response=await fetch(location.pathname,{method:"POST",body:new FormData(form,event.submitter)})
  const section=new DOMParser().parseFromString(await response.text(),"text/html").getElementById(id)
  if(!response.ok||!section)return alert("Unable to save. Check your session.")
  if(id==="hint")el(id).replaceChildren(...section.childNodes)
  else if(event.submitter.id==="save")el("save").textContent=section.querySelector("#save").textContent
  else event.submitter.textContent="Notes saved"
 }
}

function showTarget(){
 const item=document.getElementById(location.hash.slice(1))
 if(item?.tagName==="ARTICLE")item.querySelector("details")?.setAttribute("open","")
}
window.addEventListener("hashchange",showTarget)
showTarget()
if(el("folder")){
 const desk=document.querySelector(".desk")
 const selectPanel=name=>{
  desk.dataset.current=name
  for(const b of document.querySelectorAll("[data-panel]"))b.setAttribute("aria-pressed",String(b.dataset.panel===name))
 }
 el("folder").onclick=()=>desk.classList.toggle("closed")
 for(const b of document.querySelectorAll("[data-panel]"))b.onclick=()=>selectPanel(b.dataset.panel)
 el("matches").addEventListener("click",()=>selectPanel("source"),true)
 for(const link of document.querySelectorAll(".jump a"))link.onclick=()=>{
  if(["#review","#hint"].includes(link.hash))selectPanel("findings")
  if(link.hash==="#note")selectPanel("source")
 }
 selectPanel(document.querySelector(".errorlist,[role=alert]:not(:empty)")?"findings":"source")
 desk.addEventListener("click",e=>{if(e.target.closest("#observe,#annotate"))selectPanel("findings")},true)
}
