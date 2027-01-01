import {readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';
import assert from 'node:assert/strict';
const html=readFileSync('studio.html','utf8');
const elements=new Map();
class Element {
  constructor(id) {
    this.value=''; this.children=[]; this.attrs={}; this.dataset={}; this.textContent='';
    this.events={}; this.disabled=false; this.hidden=false; this.id=id;
  }
  set id(name) { if(name)elements.set(name,this); }
  append(...kids) {this.children.push(...kids);}
  replaceChildren(...kids) {this.children=kids;this.value=kids[0]?.value||'';}
  setAttribute(key,val){this.attrs[key]=val;}
  addEventListener(name,handler){(this.events[name]??=[]).push(handler);}
  input(val){this.value=val;for(const func of this.events.input||[])func();}
}
for(const id of html.matchAll(/ id="([^"]+)"/g)){new Element(id[1]);}
const get=id=>elements.get(id);
get('library').textContent=html.split('type="application/json">')[1].split('</script>')[0];
let copied;
const sandbox={
  document:{documentElement:{},getElementById:get,createElement:()=>new Element(),querySelectorAll:()=>[]},
  navigator:{clipboard:{writeText:async val=>{copied=val}}},
  Image:Element,Option:class{constructor(text,value){this.textContent=text;this.value=value;}},
};
const code=[...html.matchAll(/<script(?: id="engine")?>([\s\S]*?)<\/script>/g)].map(m=>m[1]).join('\n');
runInNewContext(code,sandbox);
const demo=name=>readFileSync('examples/'+name+'.txt','utf8').trim();
assert.equal(get('out').value,demo('night-market'));
get('tiles').children[2].events.click[0]();
assert.equal(get('out').value,demo('wash-cycle'));
get('language').onclick();
assert.equal(get('preset').value,'wash-cycle');
get('mode').input('classic');
assert.equal(get('out').value.split('\n').length,3);
get('mode').input('directed');
get('preset').onchange({target:{value:''}});
assert.ok(get('copy').disabled);
get('scene').input('Metro {scene} $&');
get('sign').input('南京復興');
get('reference').input('scene-style');
await get('copy').onclick();
assert.ok(copied.includes('南京復興') && copied.includes('Metro {scene} $&') && copied.includes('Use image 2 only'));
get('reset').onclick();
assert.equal(get('out').value,demo('night-market'));
console.log('Control logic passed for initialization, samples, language, mode, custom text, reference, copy, reset.');
get('batch').checked = true;
get('batch').events.change[0]();
get('scene').input('第一行\n第二行');
assert.equal(get('out').value.split('\n\n').length,2);
get('scene').input('第一行\n[scene]');
assert.equal(get('out').value,'');
assert.ok(get('save').disabled && get('copy').disabled);
assert.ok(get('feedback').textContent.includes('2'));
get('scene').input('第一行\n第二行');
get('language').onclick();
assert.equal(get('out').value.split('\n\n').length,2);
get('reset').onclick();
assert.equal(get('batch').checked,false);
assert.equal(get('out').value,demo('night-market'));
console.log('Batch toggle, validation, language and reset passed.');
