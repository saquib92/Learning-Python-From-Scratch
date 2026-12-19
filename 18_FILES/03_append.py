# append to an existing file called John Doe.txt 
# it should add data about john doe home town

f = open("John Doe.txt", "a")

string = '''
John Doe initially lives in Phoenix, Arizona. He is very nice guy

'''

f.write(string)

f.close()