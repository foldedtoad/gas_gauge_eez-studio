#
pushd .
cd app
mpremote connect /dev/ttyACM0 cp main.py app_main.py hw.py ui.py synckeeper.py screens/*.py :
mpremote connect /dev/ttyACM0 reset
popd 
