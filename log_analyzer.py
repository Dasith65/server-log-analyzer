import os
import sys
from datetime import datetime

def check_log(filename):

    count_error = 0
    count_warning = 0
    count_nice = 0
    if os.path.exists(filename):
       print(filename, "file found")
       try:
          with open(filename, "r") as file:
              for line in file:
                  if "error" in line.lower():
                    count_error += 1
                    print(line.strip())
                  elif "warning" in line.lower():
                    count_warning += 1
                    print(line.strip())
                  elif "nice" in line.lower():
                    count_nice += 1
                    print(line.strip())
       except Exception as e:
          print("When file reading got wrong", e)

       print("Total error", count_error)
       print("Total warning", count_warning)
       print("Total nice =", count_nice)
       now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
       with open("report.txt", "a") as report:
           report.write(f"{now} | {filename} | Error:{count_error} | Warning: {count_warning}\n")
       print("Report Sended to report.txt")

    else:
        print(filename, "file not found")

check_log(sys.argv[1])
