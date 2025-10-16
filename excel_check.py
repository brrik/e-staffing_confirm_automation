import pandas as pd
import os

def exit_as_error(err_sent):
    print("ERROR:", err_sent)
    input("Enter押下で処理を終了する:")
    exit()

def replace_shift(item):
    daytime_list = ["日1", "日2", "プ定", "プ", "DC", "A", "WL", "平常"]
    if item in daytime_list:
        return "日勤"
    else:
        return item

def find_row_index_by_col(df, col_index: int, keyword: str):
    """
    指定列の中で、特定文字列が初めて現れる行インデックスを返す
    引数:
        df: pandas.DataFrame
        col_index: 検索対象の列番号 (0始まり)
        keyword: 探したい文字列
    戻り値:
        int または None
    """
    col = df.iloc[:, col_index].astype(str)
    mask = col.str.contains(keyword, na=False)
    if mask.any():
        return mask[mask].index[0]  # 最初にTrueになった行index
    return None


def find_col_index_by_row(df, row_index: int, keyword: str):
    """
    指定行の中で、特定文字列が初めて現れる列インデックスを返す
    引数:
        df: pandas.DataFrame
        row_index: 検索対象の行番号 (0始まり)
        keyword: 探したい文字列
    戻り値:
        int または None
    """
    row = df.iloc[row_index, :].astype(str)
    mask = row.str.contains(keyword, na=False)
    if mask.any():
        first_col_label = mask[mask].index[0]  # 最初に見つかった列名
        return df.columns.get_loc(first_col_label)  # 列名→整数位置に変換
    return None


def main():
    # 同一のフォルダ配下にあるExcelファイルを見つける
    current_dir = os.getcwd()
    found_excels = [f for f in os.listdir(current_dir) if f.endswith(".xlsx")]

    # Excelファイルが見つからなかった場合、処理を終了
    if not found_excels:
        exit_as_error("Excelファイルが見つかりませんでした。")

    # 最初に見つかったExcelファイルを指定する
    tar_file = found_excels[0]
    # Pandasで読み込み
    df = pd.read_excel(tar_file, sheet_name=0)
    df = df.fillna("")

    # 2列目の7行目から読み込み：運用員の氏名取得
    names_col = df.iloc[7:,2]
    # 宿、って文字列が出てくるところまでを切り抜き
    name_mask = find_row_index_by_col(df, 2, "宿")
    if not name_mask == None:
        names = df.iloc[7:name_mask, 2]
        # 処理がややこしくなるので、全角スペースで区切られている場合は半角に置換
        saniterized_names = names.astype(str).str.replace("　", " ")
        index_list = [[i, name] for i, name in zip(saniterized_names.index,saniterized_names)]

        # names : Excelで操作するようの名前リスト
        # saniterized_names : その他で操作するようの、消毒済み名前リスト
        # index_list : saniteriszed_namesと、各人の行番号をまとめたリスト

    else:
        exit_as_error("氏名欄の終了タグ「宿」が見つかりませんでした。氏名を取得できません。")

    date_mask_row = find_row_index_by_col(df, 2, "日付")
    date_mask_last_col = find_col_index_by_row(df, date_mask_row, "○")

    dates_df = df.iloc[date_mask_row,3:date_mask_last_col]
    dates = list(dates_df)
    dates_list = []
    for date in dates:
        dates_list.append(str(date).split(" ")[0])

    all_user_dict = dict()
    for idx in index_list:
        row = idx[0]
        name = idx[1]
        shift_items = df.iloc[row, 3:date_mask_last_col].to_list()
        shift_dict = dict()
        for d,s in zip(dates_list, shift_items):
            shift = replace_shift(s)
            day = str(int(d.split("-")[2])) + "日"
            shift_dict[day] = shift
        all_user_dict[name] = shift_dict
    
    return all_user_dict

if __name__ == "__main__":
    data = main()
    print(data)