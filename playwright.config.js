const {defineConfig}=require('@playwright/test')
module.exports=defineConfig({
 testDir:"e2e",timeout:120000,workers:1,
 use:{baseURL:"http://127.0.0.1:8174",launchOptions:{executablePath:process.env.CHROMIUM}},
 webServer:{command:"python manage.py runserver 127.0.0.1:8174 --noreload",url:"http://127.0.0.1:8174/api/v1/health/",stderr:"pipe"}
})
