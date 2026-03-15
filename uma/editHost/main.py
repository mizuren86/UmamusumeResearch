import socket
import os
import sys
import io

# 強制變更標準輸出入的編碼為 UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

def edit_hosts_file(domain_list):
    """
    Edits the Windows hosts file to map domains to their IP addresses.

    Args:
      domain_list: A list of domains to add to the hosts file.
    """

    hosts_path = r"C:\Windows\System32\drivers\etc\hosts"

    try:
        # 先讀取當前的 hosts 檔案內容
        with open(hosts_path, 'r', encoding='UTF8') as hosts_file:
            existing_lines = hosts_file.readlines()

        # 保留不包含指定域名的舊條目
        filtered_lines = []
        for line in existing_lines:
            # 檢查當前行是否包含需要修改的域名，如果不包含則保留
            if not any(domain in line for domain in domain_list):
                filtered_lines.append(line)

        new_entries = []
        # 將新條目解析並追加到最下方
        for domain in domain_list:
            try:
                ip_address = socket.gethostbyname(domain)
                new_entry = f"{ip_address} {domain}\n"
                new_entries.append(new_entry)
                print(f"成功解析 {domain} 之 IP {ip_address} 並更新成功")
            except socket.gaierror:
                print(f"無法解析   {domain} 之IP address 導致更新失敗")

        # 寫回檔案，先寫入原始檔案（去除了重複域名）
        with open(hosts_path, 'w', encoding='UTF8') as hosts_file:
            hosts_file.writelines(filtered_lines)  # 先寫入過濾後的舊內容
            hosts_file.writelines(new_entries)  # 再在末尾追加新的條目

    except (PermissionError, FileNotFoundError) as e:
        if isinstance(e, PermissionError):
            print("您需要管理員權限來修改該檔案。")
        elif isinstance(e, FileNotFoundError):
            print("檔案找不到，請檢查檔案路徑是否正確。")

# Example usage
domains = ["api-umamusume.cygames.jp",
            "prd-storage-umamusume.akamaized.net",
            "prd-storage-app-umamusume.akamaized.net",
            "prd-storage-game-umamusume.akamaized.net",
            "apidgp-gameplayer.games.dmm.com",
            "api-priconne-redive.cygames.jp",
            "api.games.umamusume.jp"]



edit_hosts_file(domains)
print("程序已完成。")
input("按任意鍵繼續...")
