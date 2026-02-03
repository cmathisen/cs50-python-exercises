def main():
    name = input('File name: ').strip().lower()

    if '.' not in name:
        print('application/octet-stream')
        return

    fileParts = name.split('.')
    match fileParts[-1]:
        case 'gif':
            print('image/gif')
        case 'jpg' | 'jpeg':
            print('image/jpeg')
        case 'png':
            print('image/png')
        case 'pdf':
            print('application/pdf')
        case 'txt':
            print('text/plain')
        case 'zip':
            print('application/zip')
        case _:
            print('application/octet-stream')

main()
