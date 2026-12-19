# write to a file called John Doe.txt iot should contain data about john doe

f = open("John Doe.txt", "w")

string = '''
John Doe is a nice guy. He lives in Nyc and he works with python his favorite package is pandas

'''

f.write(string)

f.close()