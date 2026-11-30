# Genera index.html (documento completo) a partir de app.html
s=open('app.html',encoding='utf-8').read()
head,body=s.split('<!--BODY-->',1)
open('index.html','w',encoding='utf-8').write('<!DOCTYPE html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'+head.strip()+'\n</head>\n<body>\n'+body.strip()+'\n</body>\n</html>\n')
