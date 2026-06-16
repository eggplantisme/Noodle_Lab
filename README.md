# QinChuan
A restaurant website for QinChuan.

## Server end

`git pull origin` for pull the newest code from github. If necessary, use  `git reset --hard` to ignore merge.

If some root path changed, such as the folder name of wsgi.py, use `sudo nano /etc/systemd/system/gunicorn.service` to modify correspondingly.

Then  

`sudo systemctl daemon-reload`

`sudo systemctl restart gunicorn`

restart gunicorn. The nginx do not need to be restart.

