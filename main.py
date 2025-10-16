import shift_check
import excel_check


print("\n----------\n")
print("E-staffingの標準外勤務を確認します...\n\n")
online_datas = shift_check.main()
excel_datas = excel_check.main()

online_keys = online_datas.keys()
print("\n----------\n")
print("ExcelとE-staffingの差分確認を実行します...\n\n")
for k in online_keys:
    print(k)
    for d,s in online_datas[k].items():
        es = excel_datas[k][d]
        err_msg = "問題なし"
        if s != es:
            err_msg = "シフトと差分あり、注意"
        print(f"\t{d}\tE-Staffing:{s}\tExcel:{es}\t{err_msg}")