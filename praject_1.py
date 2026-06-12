from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
import time
driver = webdriver.Chrome()        
driver.implicitly_wait(20)       
driver.maximize_window()
class open():
    def page_opening(self):
        driver.get("https://testautomationpractice.blogspot.com/")
class details(open):
    def per_det(self):
        driver.find_element(By.XPATH,'//input[@id="name"]').send_keys('raju kumar')
        driver.find_element(By.XPATH,'//input[@id="email"]').send_keys('dudekula@gmail.com')
        driver.find_element(By.ID,"phone").send_keys('9515239713')
        #driver.execute_script("Window.scrollBy(0,200)")
        driver.find_element(By.ID,"textarea").send_keys('dorno no5/72,rangapurm,narpala,ananthapur')
        driver.find_element(By.ID,"male").click()
        
class another_ditels(details):
    def anot_dets(slef):
        driver.find_element(By.ID,"monday").click()
        country=driver.find_element(By.ID,"country")
        country1=Select(country)
        country1.select_by_index(3)
        c=driver.find_element(By.ID,"colors")
        colors=Select(c)
        colors.select_by_value("green")
        select_element=driver.find_element(By.ID,"animals")
        animals=Select(select_element)
        animals.select_by_value("elephant")
        
class datepick(another_ditels):
    def date(slef):
        driver.find_element(By.ID,"datepicker").send_keys('09/08/2003')
        driver.find_element(By.ID,"txtDate").send_keys('21/3/2003')
        driver.find_element(By.ID,"start-date").send_keys('30/23/1990')
        driver.find_element(By.ID,"end-date").send_keys('24/3/2026')
        driver.find_element(By.XPATH,'//*[@class="submit-btn"]').click()
        text=driver.find_element(By.ID,"result")
        print("\n\n i choosen days is :: ",text.text)
        
class uplodefile(datepick):
    def file(self):
        file=r""
        file=r""
        file=r"C:\Users\dell\Pictures\Saved Pictures"
        driver.find_element(By.ID,"singleFileInput").send_keys(file)
        driver.find_element(By.XPATH, "//button[@type='submit']").click()
        text1=driver.find_element(By.ID,"singleFileStatus")
        print("\n\n singlifile::",text1.text)
        file1=r"C:\Users\dell\Pictures\Screenshots\rkj.png"
        #file2=r"C:\Users\dell\Pictures\Screenshots\sign.jpg"
        driver.find_element(By.ID,"multipleFilesInput").send_keys(file1)
        driver.find_element(By.XPATH, "//button[@type='submit']").click()
        text2=driver.find_element(By.ID,"multipleFilesStatus")
        print("\n\n this muliplefil::",text2.text)
        time.sleep(2)
class staticwebtable(uplodefile):
    def table(self):
        driver.find_element(By.ID,"input1").send_keys('this a frome sactions')
        driver.find_element(By.ID,"btn1").click()
        driver.find_element(By.ID,"input2").send_keys('raju kumar')
        driver.find_element(By.ID,"btn2").click()
        driver.find_element(By.ID,"input3").send_keys('a frome is RG')
        driver.find_element(By.ID,"btn3").click()

        driver.find_element(By.XPATH,'//a[@href="https://testautomationpractice.blogspot.com/p/gui-elements-ajax-hidden.html"]').click()
        driver.find_element(By.ID,"input1").send_keys('kiran')
        driver.find_element(By.ID,"toggleInput").send_keys('raju kumar')
        driver.find_element(By.ID,"checkbox1").click()
        driver.find_element(By.ID,"toggleCheckbox").click()
        driver.find_element(By.ID,"checkbox2").click()

        driver.execute_script("window.scrollBy(0,-1200)")
        time.sleep(3)
class tabs(staticwebtable):
    def such(self):
        driver.find_element(By.ID,"Wikipedia1_wikipedia-search-input").send_keys('raju kumar')
        driver.find_element(By.XPATH,'//*[@class="wikipedia-search-button"]').click()
        driver.find_element(By.XPATH,'//*[@class="start"]').click()
class alert(tabs):
    def popups(self):
        driver.find_element(By.ID,"alertBtn").click()
        alert1=driver.switch_to.alert
        print('\n\n',alert1.text)
        alert1.accept()
        driver.find_element(By.ID,"confirmBtn").click()
        alert2=driver.switch_to.alert
        print('/n/n',alert2.text)
        alert2.accept()
        driver.find_element(By.ID,"confirmBtn").send_keys('raju kumar')
        alert3=driver.switch_to.alert
        print('/n',alert3.text)
        alert3.accept()
        text=driver.find_element(By.ID,"demo")
        print("\n\n hii raju kumar how are you tody::",text.text)

inst=alert()
inst.page_opening()
inst.per_det()
inst.anot_dets()
inst.date()
inst.file()
inst.table()
inst.such()
inst.popups()

