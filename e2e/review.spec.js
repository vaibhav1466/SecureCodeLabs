const {test,expect}=require('@playwright/test')
const {execFileSync}=require('node:child_process')
const {randomUUID}=require('node:crypto')

test("study changes, reason across files and complete revision",async({page})=>{
 test.setTimeout(150000)
 const errors=[]
 page.on('pageerror',e=>errors.push(e.message))
 const email=randomUUID()+"@example.invalid", password=randomUUID()
 execFileSync("python",["manage.py","shell","-c","from django.contrib.auth.models import User;import os;User.objects.create_user(os.environ['NAME'],password=os.environ['PW'])"],{env:{...process.env,NAME:email,PW:password}})
 const click=name=>page.getByRole('button',{name,exact:true}).click()
 await page.setViewportSize({width:1440,height:1000})
 await page.goto('/accounts/login/')
 await page.fill('#id_username',email)
 await page.fill('#id_password',password)
 await click('Sign in')
 await page.waitForURL("**/dashboard/")
 await page.goto("/compare/")
 await expect(page.getByText("Limit a roster export")).toBeVisible()
 await page.goto("/snippets/")
 await page.fill("#query","Complete the library lookup")
 await expect(page.locator("article:visible")).toHaveCount(1)
 for(const [id,answers] of [['book-search',[0,1]],['collection-policy',[0,2]],['preview-reader',[1,2]],['form-policy',[0,1]],['dispatch-summary',[0,2]],['reading-journal',[1,2]]]){
   await page.goto('/labs/'+id+'/')
   await expect(page.locator('#feedback')).toHaveCount(0)
   await page.selectOption('#id_verdict',id==='book-search'?'change':'satisfies')
   await page.fill('#id_rationale',"The response contract matches the documented boundary.")
   await page.fill("#id_verification","Check normal and empty results.")
   if(id==='book-search'){
     await click("Edit")
     await page.keyboard.press("Control+a")
     await page.keyboard.insertText("def find_books(connection, author):\n    return list(connection.execute('SELECT title FROM books WHERE author = ?', (author,)))")
     await click("Submit review")
     await expect(page.locator('#code')).toContainText("SELECT title")
     await expect(page.locator('#id_rationale')).toHaveValue(/contract/)
     await click('Edit')
     await page.keyboard.press('Control+a')
     await page.keyboard.insertText(require('../labs/book-search/manifest.json').reference_code)
   }
   if(id==='preview-reader'){
     await expect(page.getByText('Before',{exact:true})).toBeVisible()
     await page.screenshot({path:'docs/images/change.png'})
   }
   if(id==='dispatch-summary'){
     await page.click('#observe')
     for(const field of ['title','category','requirement','behavior','cause','impact','advice','verification','severity'])
       await page.fill('#id_obs-0-'+field,'Only a count is returned')
     for(const field of ['summary','scope','counterpoint','boundary','recommendation','verification'])
       await page.fill('#id_'+field,'Verify the identity hook separately.')
   }
   if(id==='reading-journal'){
     await page.fill('[name=notes]',"Record selection matters.")
     await page.locator(".explorer").evaluate(e=>e.open=true)
     await page.fill("#findAll","filter(reader")
     await page.locator("#matches button").first().click()
     await click("Add observation")
     await expect(page.locator('#id_obs-0-start')).toHaveValue("4")
     await expect(page.locator('#id_obs-0-file')).toHaveValue("service.py")
     await page.locator("#tabs").getByText("tests.py").click()
     await expect(page.locator('[name=notes]')).toHaveValue("Record selection matters.")
     await click("Add observation")
     for(const i of [0,1]){
       for(const field of ['title','category','requirement','behavior','cause','impact','advice','verification','severity']){
         await page.fill('#id_obs-'+i+'-'+field,'Document scoped records '+i)
       }
     }
     await page.evaluate(()=>window.scrollTo(0,0))
     await page.screenshot({path:'docs/images/repository.png'})
   }
   for(const a of answers)await page.getByLabel(require('../labs/'+id+'/manifest.json').choices[a],{exact:true}).check()
   await click("Submit review")
   await expect(page.locator("#feedback")).toContainText("100/100")
   if(id==="book-search"){await page.locator("#secure").evaluate(el=>el.scrollIntoView());await page.screenshot({path:"docs/images/difference.png"})}
   await page.fill('[name=revision]',"Recheck the contract with a boundary case.")
   for(const input of await page.locator(".mark input").all())await input.fill("5")
   await click("Save self-assessment")
   await expect(page.locator("#revision")).toContainText("30/100")
 }
 await page.getByText('View report').click()
 await expect(page.locator("main")).toContainText("Document scoped records 1")
 expect(errors).toEqual([])
})
