import myrequest
import re
import os

for i in range(1, 4):
    with open(str(i) + '页.txt', 'r', encoding='utf-8') as f:
        text = f.read()
    # 第i页查找标题
    pattern = re.compile('target=_blank>(.*?)</a>')
    titles = pattern.findall(text)
    # 第i页查找新闻内容页地址
    pattern2 = re.compile('<li><a href=\'(.*?)\' target')
    urls = pattern2.findall(text)

    for j in range(0,10):
        title = titles[j]
        folder_name = title.strip()  # 去除标题两边的空格
        base_path = "./"
        folder_name = re.sub(r'[\\/*?:"<>|]', '', folder_name.strip())
        full_folder_path = os.path.join(base_path, folder_name)

        # 尝试创建文件夹
        if not os.path.exists(full_folder_path):  # 检查文件夹是否存在
            os.mkdir(full_folder_path)  # 创建文件夹


        with open(str(i)+'_'+str(j) + "/"+str(i)+'_'+str(j)+'.txt', 'r', encoding='utf-8') as f:
            text2=f.read()
            times = re.findall(r'<div class="col-1-1 fl">\s*(\d{4}年\d{1,2}月\d{1,2}日\d{1,2}:\d{2})\s*\|', text2)
            contents = re.findall('<p style="text-indent: 2em;">(.*?)<tr></tr></table></center>',
                                    text2,
                                    flags=re.DOTALL)
            # 部分新闻全文为图片,引起content数组越界,加入检测
            if contents:
                content = re.sub('<.*?>', '', contents[0])
            else:
                # 处理列表为空的情况
                content = ""
            # 文件以标题命名
            with open(full_folder_path + "/" + folder_name + '.txt', 'w', encoding='utf-8') as f1:

                f1.write('标题:' + titles[0] + '\n')
                f1.write('发布时间:' + times[0] + '\n')
                f1.write(content)

        # 调试阶段,将下文注释,避免使用requests频繁访问引起屏蔽,完全分离数据采集与数据清洗
        phos = re.findall('center;"><img src="(.*?)"', text2)
        k = 0
        for pho in phos:
            img = myrequest.get('http://finance.people.com.cn' + pho)
            k += 1
            ext = pho.split('.')[-1]
            with open(full_folder_path + "/" + str(k) + '.' + ext, 'wb') as img_file:
                img_file.write(img.content)