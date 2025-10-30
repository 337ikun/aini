import myrequest
import re
import os
for i in range (1,4):
        r = myrequest.get("http://finance.people.com.cn/GB/70846/index"+str(i)+".html")

            # 带上上面的for,在另一个文件执行一次即可
        with open(str(i)+'页.txt','w',encoding='utf-8')as f:
                f.write(r.text)

        with open(str(i) + '页.txt', 'r', encoding='utf-8') as f:
                text = f.read()
        pattern = re.compile('target=_blank>(.*?)</a>')
        titles = pattern.findall(text)
        pattern2 = re.compile('<li><a href=\'(.*?)\' target')
        urls = pattern2.findall(text)
        for j in range(0, 10):
                title = titles[j]
                folder_name = str(i)+'_'+str(j).strip()  # 去除标题两边的空格
                base_path = "./"
                folder_name = re.sub(r'[\\/*?:"<>|]', '', folder_name.strip())
                full_folder_path = os.path.join(base_path, folder_name)

                # 尝试创建文件夹
                if not os.path.exists(full_folder_path):  # 检查文件夹是否存在
                        os.mkdir(full_folder_path)  # 创建文件夹

                # 文件以标题命名
                with open(str(i)+'_'+str(j) + "/"+folder_name +'.txt', 'w', encoding='utf-8') as f:

                        r = myrequest.get('http://finance.people.com.cn' + urls[j])
                        f.write(r.text)