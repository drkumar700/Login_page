#playwaright
import asyncio
from playwright.async_api import async_playwright
async def raju():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page =await  context.new_page()
        await page.goto("https://testautomationpractice.blogspot.com/")
        
        await page.fill("#name","Raju kumar")
        await page.fill("#email", "dudekularajukumar@gmail.com")
        await page.fill("#phone", "9515239736")
        await page.fill("#textarea", "jammalamadugu,produtur,kapada")
        await page.click("#male")
        await page.click("#sunday")
        await page.select_option("#country","japan")
        await page.select_option("#colors","white")
        await page.select_option("#animals","lion")
        await page.fill("#datepicker", "9/8/2003")
        await page.evaluate("window.scrollBy(0, 1000)")
        await page.fill("#txtDate","6/4/2992")
        await page.fill("#start-date", "3/5/2004")
        await page.fill("#end-date","4/5/1990")
        await page.click("#submit-btn")
        print("found error here")
#uplode fille
        await page.set_input_files("#singleFileInput",r"C:/Users/dell/Pictures/Screenshots/sign.jpg") 
        await page.click("input[type='submit']")
        await page.set_input_files("#multipleFilesInput",r"C:/Users/dell/Pictures/Screenshots/sign.jpg")
        await page.click("input[type='submit']")

#FROME
        await page.fill("#input1","kumar")
        await page.click("#btn1")
        await page.fill("#input2", "mohan")
        await page.click("#btn2")
        await page.fill("#input3", "trisundar")
        await page.click("#btn3")

        await page.click("xpath=//a[@href='https://testautomationpractice.blogspot.com/p/gui-elements-ajax-hidden.html']")
        await page.fill("#input1","trisunder")
        await page.click("#toggleInput")
        await page.click("#checkbox1")
        await page.click("#toggleCheckbox")
        await page.click("#checkbox2")
        await page.click("#loadContent")
#dowlode the fill
        await page.click("xpath=//a[@href='https://testautomationpractice.blogspot.com/p/download-files_25.html']")
        await page.fill("inputText","this dowlode by PDF and also in parpased ")
        await page.click("generateTxt")
        await page.click("generatePdf")
        await page.click("generatePDFFile()")
        await page.fill("Wikipedia1_wikipedia-search-input","Raju kumar")
        await page.click("wikipedia-search-button")
        await page.click("stop")
        await page.click("")

#asyncio.run(raju)


            


