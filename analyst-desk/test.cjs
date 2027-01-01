const assert=require('node:assert/strict'), fs=require('node:fs'),vm=require('node:vm')
const script=fs.readFileSync('dist/index.html','utf8').split('<script>')[1].split('</script>')[0]
let nodes={},stored
const sandbox={assert,console,localStorage:{getItem:()=>stored,setItem:(k,v)=>stored=v},document:{querySelector:k=>nodes[k]??={}},scrollTo(){},FormData:class {constructor(x){return Object.entries(x)}}}
vm.runInNewContext(script+String.raw`
assert.equal(page,11)
assert.match($('#view').innerHTML,/Save and start scoping/)
assert.equal(controls.length,45)
assert.equal(questions.length,16)
for(let i=0;i<13;i++){go(i);assert.ok($('#view').innerHTML.length)}
let out;file=(name,body)=>out=body
csv();assert.equal(out.split('\r\n').length,46)
go(5);csv();assert.equal(out.split('\r\n').length,13)
download();assert.equal(JSON.parse(out).records.length,3)
scopeSet(5,'No');assert(!controls.filter(active).some(c=>c.q===5))
scopeSet(5,'Unsure');assert(controls.filter(active).some(c=>c.q===5))
startCompany({preventDefault(){},target:Object.fromEntries(intake.map(k=>[k,'Test']))})
assert.equal(page,2);assert.equal(data.companies.length,2)
assert.equal(stage().tested,0); assert.equal(stage().total,45)
go(12);assert.match($('#view').innerHTML,/No findings recorded/)
assert.doesNotMatch($('#view').innerHTML,/NaN|Infinity/)
d.answers[0]={status:'Fail'};draw();assert.match($('#view').innerHTML,/1 gaps need/)
assert.equal(data.companies[0].answers[0].status,'Partial')
d.answers[0]={status:'Verified',reviewer:'test',evidence:'ref'};draw()
assert.match($('#view').innerHTML,/1 verified/);assert.equal(pct(1,45),2)
console.log('All checks passed')
`,sandbox)
