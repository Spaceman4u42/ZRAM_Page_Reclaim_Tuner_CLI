def main():
 import os,json
 print(json.dumps(dict(tool='ZRAM_Page_Reclaim_Tuner_CLI',load=os.getloadavg())))
if __name__=="__main__": main()
