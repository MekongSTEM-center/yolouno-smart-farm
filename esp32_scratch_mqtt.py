from lcd1602 import *
from relay_4chs import *
from mqtt_as import MQTTClient, config
from yolo_uno import *
from dht20 import *
from pins import *

cfg = config.copy()

# --- THIẾT LẬP LWT (LAST WILL AND TESTAMENT) ---
cfg['will'] = ('V10', 'OFFLINE', True, 0)

def payload_text(value):
  if isinstance(value, bytes):
    try:
      return value.decode().strip()
    except Exception:
      return str(value).strip()
  return str(value).strip()

def payload_int(value, fallback):
  try:
    return int(float(payload_text(value)))
  except Exception as error:
    print('Bad MQTT number:', value, error)
    return fallback

def payload_bool(value, fallback=False):
  text = payload_text(value).upper()
  if text in ('1', 'ON', 'TRUE', 'YES', 'BAT'):
    return True
  if text in ('0', 'OFF', 'FALSE', 'NO', 'TAT'):
    return False
  return fallback

def values_ready(*values):
  for value in values:
    if value == None:
      return False
  return True

# Nâng cấp hàm safe_publish để hỗ trợ tính năng Retain
async def safe_publish(topic, value, retain=False):
  if value == None:
    return
  try:
    await mqtt_client.publish(topic, value, retain=retain)
  except Exception as error:
    print('MQTT publish failed:', topic, error)

async def LCD_hi_E1_BB_83n_th_E1_BB_8B_nhi_E1_BB_87t__C4_91_E1_BB_99():
  global Nhiet_do, check_connect, nguong_Bat_Den, nguong_Tat_Den, nguong_Do_Am, thoi_gian_tuoi_nuoc, nguong_Bat_Quat, nguong_Tat_Quat, Do_am_kk, manual_mode, bom_IoT, Do_sang, Do_am_dat_1, Do_am_dat_2, den_IoT, quat_IoT
  lcd1602.show(str((''.join([str(x) for x in ['T:', Nhiet_do, '*C']]))), 1 - 1, 1 - 1)

async def LCD_hi_E1_BB_83n_th_E1_BB_8B__C4_91_E1_BB_99__E1_BA_A9m_kk():
  global Nhiet_do, check_connect, nguong_Bat_Den, nguong_Tat_Den, nguong_Do_Am, thoi_gian_tuoi_nuoc, nguong_Bat_Quat, nguong_Tat_Quat, Do_am_kk, manual_mode, bom_IoT, Do_sang, Do_am_dat_1, Do_am_dat_2, den_IoT, quat_IoT
  lcd1602.show(str((''.join([str(x2) for x2 in ['H:', Do_am_kk, '%']]))), 1 - 1, 11 - 1)

async def on_mqtt_msg_V7(topic, msg):
  global Nhiet_do, check_connect, nguong_Bat_Den, nguong_Tat_Den, nguong_Do_Am, nguong_Bat_Quat, nguong_Tat_Quat, thoi_gian_tuoi_nuoc, Do_am_kk, manual_mode, bom_IoT, Do_sang, Do_am_dat_1, Do_am_dat_2, den_IoT, quat_IoT, snapshot, i, list2
  msg = payload_text(msg)
  if msg == '1':
    if manual_mode:
      relay.set_relay(1, 1)
      bom_IoT = True
  else:
    relay.set_relay(1, 0)
    bom_IoT = False

async def LCD_hi_E1_BB_83n_th_E1_BB_8B__C3_A1nh_s_C3_A1ng():
  global Nhiet_do, check_connect, nguong_Bat_Den, nguong_Tat_Den, nguong_Do_Am, thoi_gian_tuoi_nuoc, nguong_Bat_Quat, nguong_Tat_Quat, Do_am_kk, manual_mode, bom_IoT, Do_sang, Do_am_dat_1, Do_am_dat_2, den_IoT, quat_IoT
  lcd1602.show(str(('LUX:' + str(Do_sang))), 2 - 1, 1 - 1)

async def on_mqtt_msg_V8(topic, msg):
  global Nhiet_do, check_connect, nguong_Bat_Den, nguong_Tat_Den, nguong_Do_Am, nguong_Bat_Quat, nguong_Tat_Quat, thoi_gian_tuoi_nuoc, Do_am_kk, manual_mode, bom_IoT, Do_sang, Do_am_dat_1, Do_am_dat_2, den_IoT, quat_IoT, snapshot, i, list2
  msg = payload_text(msg)
  if msg == '1':
    if manual_mode:
      relay.set_relay(2, 1)
      quat_IoT = True
  else:
    relay.set_relay(2, 0)
    quat_IoT = False

async def LCD_hi_E1_BB_83n_th_E1_BB_8B__C4_91_E1_BB_99__E1_BA_A9m__C4_91_E1_BA_A5t_1():
  global Nhiet_do, check_connect, nguong_Bat_Den, nguong_Tat_Den, nguong_Do_Am, thoi_gian_tuoi_nuoc, nguong_Bat_Quat, nguong_Tat_Quat, Do_am_kk, manual_mode, bom_IoT, Do_sang, Do_am_dat_1, Do_am_dat_2, den_IoT, quat_IoT
  lcd1602.show(str(('Do am 1:' + str(Do_am_dat_1))), 1 - 1, 1 - 1)

async def LCD_hi_E1_BB_83n_th_E1_BB_8B__C4_91_E1_BB_99__E1_BA_A9m__C4_91_E1_BA_A5t_2():
  global Nhiet_do, check_connect, nguong_Bat_Den, nguong_Tat_Den, nguong_Do_Am, thoi_gian_tuoi_nuoc, nguong_Bat_Quat, nguong_Tat_Quat, Do_am_kk, manual_mode, bom_IoT, Do_sang, Do_am_dat_1, Do_am_dat_2, den_IoT, quat_IoT
  lcd1602.show(str(('Do am 2:' + str(Do_am_dat_2))), 2 - 1, 1 - 1)

async def LCD_hien_thi_che_do():
  global manual_mode
  if manual_mode == None:
    mode_text = 'Dang khoi tao'
  elif manual_mode:
    mode_text = 'Thu cong'
  else:
    mode_text = 'Tu dong'
  lcd1602.show(str('Che do:'), 1 - 1, 1 - 1)
  lcd1602.show(str(mode_text), 2 - 1, 1 - 1)

async def on_mqtt_msg_V9(topic, msg):
  global Nhiet_do, check_connect, nguong_Bat_Den, nguong_Tat_Den, nguong_Do_Am, nguong_Bat_Quat, nguong_Tat_Quat, thoi_gian_tuoi_nuoc, Do_am_kk, manual_mode, bom_IoT, Do_sang, Do_am_dat_1, Do_am_dat_2, den_IoT, quat_IoT, snapshot, i, list2
  msg = payload_text(msg)
  if msg == '1':
    manual_mode = True
  else:
    manual_mode = False
  try:
    lcd1602.clear()
    await LCD_hien_thi_che_do()
  except Exception as error:
    print('LCD mode update failed:', error)

async def on_mqtt_msg_V12(topic, msg):
  global Nhiet_do, check_connect, nguong_Bat_Den, nguong_Tat_Den, nguong_Do_Am, nguong_Bat_Quat, nguong_Tat_Quat, thoi_gian_tuoi_nuoc, Do_am_kk, manual_mode, bom_IoT, Do_sang, Do_am_dat_1, Do_am_dat_2, den_IoT, quat_IoT, snapshot, i, list2
  nguong_Bat_Den = payload_int(msg, nguong_Bat_Den)

async def on_mqtt_msg_V13(topic, msg):
  global Nhiet_do, check_connect, nguong_Bat_Den, nguong_Tat_Den, nguong_Do_Am, nguong_Bat_Quat, nguong_Tat_Quat, thoi_gian_tuoi_nuoc, Do_am_kk, manual_mode, bom_IoT, Do_sang, Do_am_dat_1, Do_am_dat_2, den_IoT, quat_IoT, snapshot, i, list2
  nguong_Tat_Den = payload_int(msg, nguong_Tat_Den)

async def on_mqtt_msg_V6(topic, msg):
  global Nhiet_do, check_connect, nguong_Bat_Den, nguong_Tat_Den, nguong_Do_Am, nguong_Bat_Quat, nguong_Tat_Quat, thoi_gian_tuoi_nuoc, Do_am_kk, manual_mode, bom_IoT, Do_sang, Do_am_dat_1, Do_am_dat_2, den_IoT, quat_IoT, snapshot, i, list2
  msg = payload_text(msg)
  if msg == '1':
    if manual_mode:
      relay.set_relay(3, 1)
      den_IoT = True
      neopix.show(0, hex_to_rgb('#ffa500'))
  else:
    relay.set_relay(3, 0)
    den_IoT = False
    neopix.show(0, hex_to_rgb('#0000ff'))

async def on_mqtt_msg_V14(topic, msg):
  global Nhiet_do, check_connect, nguong_Bat_Den, nguong_Tat_Den, nguong_Do_Am, nguong_Bat_Quat, nguong_Tat_Quat, thoi_gian_tuoi_nuoc, Do_am_kk, manual_mode, bom_IoT, Do_sang, Do_am_dat_1, Do_am_dat_2, den_IoT, quat_IoT, snapshot, i, list2
  nguong_Do_Am = payload_int(msg, nguong_Do_Am)

async def on_mqtt_msg_V15(topic, msg):
  global Nhiet_do, check_connect, nguong_Bat_Den, nguong_Tat_Den, nguong_Do_Am, nguong_Bat_Quat, nguong_Tat_Quat, thoi_gian_tuoi_nuoc, Do_am_kk, manual_mode, bom_IoT, Do_sang, Do_am_dat_1, Do_am_dat_2, den_IoT, quat_IoT, snapshot, i, list2
  thoi_gian_tuoi_nuoc = payload_int(msg, thoi_gian_tuoi_nuoc)

async def on_mqtt_msg_V16(topic, msg):
  global Nhiet_do, check_connect, nguong_Bat_Den, nguong_Tat_Den, nguong_Do_Am, nguong_Bat_Quat, nguong_Tat_Quat, thoi_gian_tuoi_nuoc, Do_am_kk, manual_mode, bom_IoT, Do_sang, Do_am_dat_1, Do_am_dat_2, den_IoT, quat_IoT, snapshot, i, list2
  nguong_Bat_Quat = payload_int(msg, nguong_Bat_Quat)

async def on_mqtt_msg_V17(topic, msg):
  global Nhiet_do, check_connect, nguong_Bat_Den, nguong_Tat_Den, nguong_Do_Am, nguong_Bat_Quat, nguong_Tat_Quat, thoi_gian_tuoi_nuoc, Do_am_kk, manual_mode, bom_IoT, Do_sang, Do_am_dat_1, Do_am_dat_2, den_IoT, quat_IoT, snapshot, i, list2
  nguong_Tat_Quat = payload_int(msg, nguong_Tat_Quat)

async def on_mqtt_msg_V18(topic, msg):
  global auto_light_enabled
  auto_light_enabled = payload_bool(msg, auto_light_enabled)

async def on_mqtt_msg_V19(topic, msg):
  global auto_pump_enabled
  auto_pump_enabled = payload_bool(msg, auto_pump_enabled)

async def on_mqtt_msg_V20(topic, msg):
  global auto_fan_enabled
  auto_fan_enabled = payload_bool(msg, auto_fan_enabled)

async def Hi_E1_BB_83n_th_E1_BB_8B_ban__C4_91_E1_BA_A7u():
  global Nhiet_do, check_connect, nguong_Bat_Den, nguong_Tat_Den, nguong_Do_Am, thoi_gian_tuoi_nuoc, nguong_Bat_Quat, nguong_Tat_Quat, Do_am_kk, manual_mode, bom_IoT, Do_sang, Do_am_dat_1, Do_am_dat_2, den_IoT, quat_IoT
  Nhiet_do = await dht20.atemperature()
  Do_am_kk = await dht20.ahumidity()
  Do_sang = light_A2.read_analog_percent()
  Do_am_dat_1 = 100 - (soil_A0.read_analog_percent())
  Do_am_dat_2 = 100 - (soil_A1.read_analog_percent())
  lcd1602.clear()
  await LCD_hi_E1_BB_83n_th_E1_BB_8B_nhi_E1_BB_87t__C4_91_E1_BB_99()
  await LCD_hi_E1_BB_83n_th_E1_BB_8B__C4_91_E1_BB_99__E1_BA_A9m_kk()
  await LCD_hi_E1_BB_83n_th_E1_BB_8B__C3_A1nh_s_C3_A1ng()
  await asleep_ms(3000)
  lcd1602.clear()
  await LCD_hi_E1_BB_83n_th_E1_BB_8B__C4_91_E1_BB_99__E1_BA_A9m__C4_91_E1_BA_A5t_1()
  await LCD_hi_E1_BB_83n_th_E1_BB_8B__C4_91_E1_BB_99__E1_BA_A9m__C4_91_E1_BA_A5t_2()
  await asleep_ms(3000)
  lcd1602.clear()
  await LCD_hien_thi_che_do()

async def update_sensor_values():
  global Nhiet_do, Do_am_kk, Do_sang, Do_am_dat_1, Do_am_dat_2
  try:
    Nhiet_do = await dht20.atemperature()
    Do_am_kk = await dht20.ahumidity()
    Do_sang = light_A2.read_analog_percent()
    Do_am_dat_1 = 100 - (soil_A0.read_analog_percent())
    Do_am_dat_2 = 100 - (soil_A1.read_analog_percent())
    return True
  except Exception as error:
    print('Sensor read failed:', error)
    return False

def bool_payload(value):
  if value:
    return '1'
  return '0'

# Chỉ gọi 1 lần khi kết nối xong để Broker lưu lại cấu hình mặc định (Retain)
async def publish_initial_state():
  global Nhiet_do, check_connect, nguong_Bat_Den, nguong_Tat_Den, nguong_Do_Am, thoi_gian_tuoi_nuoc, nguong_Bat_Quat, nguong_Tat_Quat, Do_am_kk, manual_mode, bom_IoT, Do_sang, Do_am_dat_1, Do_am_dat_2, den_IoT, quat_IoT, auto_light_enabled, auto_pump_enabled, auto_fan_enabled
  await update_sensor_values()
  snapshot = [
    ('V1', Nhiet_do),
    ('V2', Do_am_kk),
    ('V3', Do_am_dat_1),
    ('V4', Do_am_dat_2),
    ('V5', Do_sang),
    ('V6', bool_payload(den_IoT)),
    ('V7', bool_payload(bom_IoT)),
    ('V8', bool_payload(quat_IoT)),
    ('V9', bool_payload(manual_mode)),
    ('V12', nguong_Bat_Den),
    ('V13', nguong_Tat_Den),
    ('V14', nguong_Do_Am),
    ('V15', thoi_gian_tuoi_nuoc),
    ('V16', nguong_Bat_Quat),
    ('V17', nguong_Tat_Quat),
    ('V18', bool_payload(auto_light_enabled)),
    ('V19', bool_payload(auto_pump_enabled)),
    ('V20', bool_payload(auto_fan_enabled)),
  ]
  for item in snapshot:
    # Retain=True để bảng điều khiển Dashboard có thể tải nhanh
    await safe_publish(item[0], item[1], retain=True)
    await asleep_ms(120)

Nhiet_do = None
check_connect = None
nguong_Bat_Den = None
nguong_Tat_Den = None
nguong_Do_Am = None
nguong_Bat_Quat = None
nguong_Tat_Quat = None
thoi_gian_tuoi_nuoc = None
Do_am_kk = None
manual_mode = None
bom_IoT = None
Do_sang = None
Do_am_dat_1 = None
Do_am_dat_2 = None
den_IoT = None
quat_IoT = None
auto_light_enabled = None
auto_pump_enabled = None
auto_fan_enabled = None
snapshot = None
i = None
list2 = None
lcd1602 = LCD1602()

cfg['ssid'] = 'MEKONG STEM 5G'
cfg['wifi_pw'] = 'Mekong2025'
cfg['server'] = 'mqtt.ohstem.vn'
cfg['port'] = 1883
cfg['user'] = 'greenhouse_BNG'
cfg['password'] = ''

dht20 = DHT20()
light_A2 = Pins(A2_PIN)
soil_A0 = Pins(A0_PIN)
soil_A1 = Pins(A1_PIN)

cfg['topics'].append(('V7', on_mqtt_msg_V7))
cfg['topics'].append(('V8', on_mqtt_msg_V8))
# V10 Đã được xóa bỏ khỏi danh sách subscribe lắng nghe lệnh
cfg['topics'].append(('V9', on_mqtt_msg_V9))
cfg['topics'].append(('V12', on_mqtt_msg_V12))
cfg['topics'].append(('V13', on_mqtt_msg_V13))
cfg['topics'].append(('V6', on_mqtt_msg_V6))
cfg['topics'].append(('V14', on_mqtt_msg_V14))
cfg['topics'].append(('V15', on_mqtt_msg_V15))
cfg['topics'].append(('V16', on_mqtt_msg_V16))
cfg['topics'].append(('V17', on_mqtt_msg_V17))
cfg['topics'].append(('V18', on_mqtt_msg_V18))
cfg['topics'].append(('V19', on_mqtt_msg_V19))
cfg['topics'].append(('V20', on_mqtt_msg_V20))

def deinit():
  try:
    mqtt_client.close()
  except Exception as error:
    print('MQTT close failed:', error)

import yolo_uno
yolo_uno.deinit = deinit

mqtt_client = MQTTClient(cfg); MQTTClient.DEBUG = True

async def task_x_V_D_p():
  global Nhiet_do, check_connect, nguong_Bat_Den, nguong_Tat_Den, nguong_Do_Am, nguong_Bat_Quat, nguong_Tat_Quat, thoi_gian_tuoi_nuoc, Do_am_kk, manual_mode, bom_IoT, Do_sang, Do_am_dat_1, Do_am_dat_2, den_IoT, quat_IoT, snapshot, i, list2
  while True:
    await asleep_ms(10000)
    try:
      if not await update_sensor_values():
        continue
      try:
        lcd1602.clear()
        await LCD_hi_E1_BB_83n_th_E1_BB_8B_nhi_E1_BB_87t__C4_91_E1_BB_99()
        await LCD_hi_E1_BB_83n_th_E1_BB_8B__C4_91_E1_BB_99__E1_BA_A9m_kk()
        await LCD_hi_E1_BB_83n_th_E1_BB_8B__C3_A1nh_s_C3_A1ng()
        await asleep_ms(3000)
        lcd1602.clear()
        await LCD_hi_E1_BB_83n_th_E1_BB_8B__C4_91_E1_BB_99__E1_BA_A9m__C4_91_E1_BA_A5t_1()
        await LCD_hi_E1_BB_83n_th_E1_BB_8B__C4_91_E1_BB_99__E1_BA_A9m__C4_91_E1_BA_A5t_2()
        await asleep_ms(3000)
        lcd1602.clear()
        await LCD_hien_thi_che_do()
      except Exception as error:
        print('LCD update failed:', error)
        
      # Các cảm biến cập nhật liên tục với retain=True
      await safe_publish('V1', Nhiet_do, retain=True)
      await asleep_ms(200)
      await safe_publish('V2', Do_am_kk, retain=True)
      await asleep_ms(200)
      await safe_publish('V5', Do_sang, retain=True)
      await asleep_ms(200)
      await safe_publish('V3', Do_am_dat_1, retain=True)
      await asleep_ms(200)
      await safe_publish('V4', Do_am_dat_2, retain=True)
    except Exception as error:
      print('Sensor task failed:', error)
      await asleep_ms(2000)

async def task_P_T_K_R():
  global Nhiet_do, check_connect, nguong_Bat_Den, nguong_Tat_Den, nguong_Do_Am, nguong_Bat_Quat, nguong_Tat_Quat, thoi_gian_tuoi_nuoc, Do_am_kk, manual_mode, bom_IoT, Do_sang, Do_am_dat_1, Do_am_dat_2, den_IoT, quat_IoT, snapshot, i, list2, auto_light_enabled, auto_pump_enabled, auto_fan_enabled
  while True:
    await asleep_ms(10000)
    try:
      if not manual_mode:
        if not values_ready(Nhiet_do, Do_sang, Do_am_dat_1, Do_am_dat_2, nguong_Bat_Quat, nguong_Tat_Quat, nguong_Bat_Den, nguong_Tat_Den, nguong_Do_Am, thoi_gian_tuoi_nuoc, auto_light_enabled, auto_pump_enabled, auto_fan_enabled):
          continue
          
        if auto_fan_enabled and Nhiet_do >= nguong_Bat_Quat:
          relay.set_relay(2, 1)
          quat_IoT = True
          await safe_publish('V8', '1', retain=True)
        elif auto_fan_enabled and Nhiet_do <= nguong_Tat_Quat:
          relay.set_relay(2, 0)
          quat_IoT = False
          await safe_publish('V8', '0', retain=True)
          
        if auto_light_enabled and Do_sang <= nguong_Bat_Den:
          relay.set_relay(3, 1)
          den_IoT = True
          await safe_publish('V6', '1', retain=True)
        elif auto_light_enabled and Do_sang >= nguong_Tat_Den:
          relay.set_relay(3, 0)
          den_IoT = False
          await safe_publish('V6', '0', retain=True)
          
        if auto_pump_enabled and (Do_am_dat_1 <= nguong_Do_Am or Do_am_dat_2 <= nguong_Do_Am):
          relay.set_relay(1, 1)
          bom_IoT = True
          await safe_publish('V7', '1', retain=True)
          await asleep_ms(int(thoi_gian_tuoi_nuoc*1000))
          relay.set_relay(1, 0)
          bom_IoT = False
          await safe_publish('V7', '0', retain=True)
    except Exception as error:
      print('Automation task failed:', error)
      await asleep_ms(2000)

async def setup():
  global Nhiet_do, check_connect, nguong_Bat_Den, nguong_Tat_Den, nguong_Do_Am, nguong_Bat_Quat, nguong_Tat_Quat, thoi_gian_tuoi_nuoc, Do_am_kk, manual_mode, bom_IoT, Do_sang, Do_am_dat_1, Do_am_dat_2, den_IoT, quat_IoT, snapshot, i, list2, auto_light_enabled, auto_pump_enabled, auto_fan_enabled
  print('App started')
  lcd1602.clear()
  relay.set_relay(0, 0)
  bom_IoT = False
  den_IoT = False
  quat_IoT = False
  manual_mode = True
  nguong_Bat_Quat = 30
  nguong_Tat_Quat = 25
  nguong_Bat_Den = 50
  nguong_Tat_Den = 100
  nguong_Do_Am = 50
  thoi_gian_tuoi_nuoc = 5
  auto_light_enabled = True
  auto_pump_enabled = True
  auto_fan_enabled = True
  neopix.show(0, hex_to_rgb('#ff0000'))
  lcd1602.show(str('Wifi...'), 1 - 1, 1 - 1)
  
  while True:
    try:
      await mqtt_client.connect()
      
      # Khi kết nối thành công, lập tức báo ONLINE và cấu hình trạng thái ban đầu cho Broker
      await safe_publish('V10', 'ONLINE', retain=True)
      await publish_initial_state()
      
      break
    except Exception as error:
      print('MQTT connect failed:', error)
      await asleep_ms(3000)
      
  lcd1602.show(str('Wifi connected'), 1 - 1, 1 - 1)
  neopix.show(0, hex_to_rgb('#00ff00'))
  await asleep_ms(1000)
  try:
    await Hi_E1_BB_83n_th_E1_BB_8B_ban__C4_91_E1_BA_A7u()
  except Exception as error:
    print('Initial sensor display failed:', error)

  create_task(task_x_V_D_p())
  create_task(task_P_T_K_R())

async def main():
  await setup()
  while True:
    await asleep_ms(100)

run_loop(main())