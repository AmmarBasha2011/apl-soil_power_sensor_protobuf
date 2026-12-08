"""مولّد تلقائياً — مكتبة soil_power_sensor_protobuf لـ APL.

مكتبة soil_power_sensor_protobuf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية soil_power_sensor_protobuf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SOIL_POWER_SENSOR_PROTOBUF_FUNCS = {
    "سويل_بوير_سينسور_بروتوبوف_إعداد_ادف_تراك_سيند_إلى_UART": "soil_power_sensor_protobuf.config.adv_trace.sendToUART",
    "سويل_بوير_سينسور_بروتوبوف_إعداد_وسير_إعداد_مين": "soil_power_sensor_protobuf.config.user_config.main",
    "سويل_بوير_سينسور_بروتوبوف_إعداد_وسير_إعداد_وي_مين_نافذة": "soil_power_sensor_protobuf.config.user_config.Ui_MainWindow",
    "سويل_بوير_سينسور_بروتوبوف_إعداد_وسير_إعداد_وي_مين_نافذة_إنشاء_سطر_يديت": "soil_power_sensor_protobuf.config.user_config.Ui_MainWindow.createLineEdit",
    "سويل_بوير_سينسور_بروتوبوف_إعداد_وسير_إعداد_وي_مين_نافذة_إنشاء_لابيل": "soil_power_sensor_protobuf.config.user_config.Ui_MainWindow.createLabel",
    "سويل_بوير_سينسور_بروتوبوف_إعداد_وسير_إعداد_وي_مين_نافذة_توجل_وبلود_ميثود": "soil_power_sensor_protobuf.config.user_config.Ui_MainWindow.toggleUploadMethod",
    "سويل_بوير_سينسور_بروتوبوف_إعداد_وسير_إعداد_وي_مين_نافذة_حمّل_كونفيجوراتيون": "soil_power_sensor_protobuf.config.user_config.Ui_MainWindow.loadConfiguration",
    "سويل_بوير_سينسور_بروتوبوف_إعداد_وسير_إعداد_وي_مين_نافذة_ريسيف_فروم_UART": "soil_power_sensor_protobuf.config.user_config.Ui_MainWindow.receiveFromUART",
    "سويل_بوير_سينسور_بروتوبوف_إعداد_وسير_إعداد_وي_مين_نافذة_ساف_كونفيجوراتيون": "soil_power_sensor_protobuf.config.user_config.Ui_MainWindow.saveConfiguration",
    "سويل_بوير_سينسور_بروتوبوف_إعداد_وسير_إعداد_وي_مين_نافذة_سيتوب_جمّع_بوكسيس": "soil_power_sensor_protobuf.config.user_config.Ui_MainWindow.setupGroupBoxes",
    "سويل_بوير_سينسور_بروتوبوف_إعداد_وسير_إعداد_وي_مين_نافذة_سيتوب_ساف_اند_حمّل_بوتونس": "soil_power_sensor_protobuf.config.user_config.Ui_MainWindow.setupSaveAndLoadButtons",
    "سويل_بوير_سينسور_بروتوبوف_إعداد_وسير_إعداد_وي_مين_نافذة_سيتوب_وي": "soil_power_sensor_protobuf.config.user_config.Ui_MainWindow.setupUi",
    "سويل_بوير_سينسور_بروتوبوف_إعداد_وسير_إعداد_وي_مين_نافذة_سيند_إلى_UART": "soil_power_sensor_protobuf.config.user_config.Ui_MainWindow.sendToUART",
    "سويل_بوير_سينسور_بروتوبوف_إعداد_وسير_إعداد_وي_مين_نافذة_شو_وي_في_سيتينجس": "soil_power_sensor_protobuf.config.user_config.Ui_MainWindow.showWiFiSettings",
    "سويل_بوير_سينسور_بروتوبوف_إعداد_وسير_إعداد_وي_مين_نافذة_فاليدات_URL": "soil_power_sensor_protobuf.config.user_config.Ui_MainWindow.validateURL",
    "سويل_بوير_سينسور_بروتوبوف_إعداد_وسير_إعداد_وي_مين_نافذة_فاليدات_U_صحيح": "soil_power_sensor_protobuf.config.user_config.Ui_MainWindow.validateUInt",
    "سويل_بوير_سينسور_بروتوبوف_إعداد_وسير_إعداد_وي_مين_نافذة_فاليدات_صحيح": "soil_power_sensor_protobuf.config.user_config.Ui_MainWindow.validateInt",
    "سويل_بوير_سينسور_بروتوبوف_إعداد_وسير_إعداد_وي_مين_نافذة_فاليدات_عشري": "soil_power_sensor_protobuf.config.user_config.Ui_MainWindow.validateFloat",
    "سويل_بوير_سينسور_بروتوبوف_إعداد_وسير_إعداد_وي_مين_نافذة_هيد_وي_في_سيتينجس": "soil_power_sensor_protobuf.config.user_config.Ui_MainWindow.hideWiFiSettings",
    "سويل_بوير_سينسور_بروتوبوف_بروتو_ديكود_ديكود_ريسبونس": "soil_power_sensor_protobuf.proto.decode.decode_response",
    "سويل_بوير_سينسور_بروتوبوف_بروتو_ديكود_ديكود_ميسوريمينت": "soil_power_sensor_protobuf.proto.decode.decode_measurement",
    "سويل_بوير_سينسور_بروتوبوف_بروتو_ديكود_ديكود_وسير_كونفيجوراتيون": "soil_power_sensor_protobuf.proto.decode.decode_user_configuration",
    "سويل_بوير_سينسور_بروتوبوف_بروتو_يسب_32_ديكود_يسب_32_كوماند": "soil_power_sensor_protobuf.proto.esp32.decode_esp32command",
    "سويل_بوير_سينسور_بروتوبوف_بروتو_يسب_32_ينكود_باج_كوماند": "soil_power_sensor_protobuf.proto.esp32.encode_page_command",
    "سويل_بوير_سينسور_بروتوبوف_بروتو_يسب_32_ينكود_تيست_كوماند": "soil_power_sensor_protobuf.proto.esp32.encode_test_command",
    "سويل_بوير_سينسور_بروتوبوف_بروتو_يسب_32_ينكود_ويفي_كوماند": "soil_power_sensor_protobuf.proto.esp32.encode_wifi_command",
    "سويل_بوير_سينسور_بروتوبوف_بروتو_يسب_32_ينكود_يسب_32_كوماند": "soil_power_sensor_protobuf.proto.esp32.encode_esp32command",
    "سويل_بوير_سينسور_بروتوبوف_بروتو_ينكود_ينكود_بم_280_ميسوريمينت": "soil_power_sensor_protobuf.proto.encode.encode_bme280_measurement",
    "سويل_بوير_سينسور_بروتوبوف_بروتو_ينكود_ينكود_بوير_ميسوريمينت": "soil_power_sensor_protobuf.proto.encode.encode_power_measurement",
    "سويل_بوير_سينسور_بروتوبوف_بروتو_ينكود_ينكود_تيروس_12_ميسوريمينت": "soil_power_sensor_protobuf.proto.encode.encode_teros12_measurement",
    "سويل_بوير_سينسور_بروتوبوف_بروتو_ينكود_ينكود_تيروس_21_ميسوريمينت": "soil_power_sensor_protobuf.proto.encode.encode_teros21_measurement",
    "سويل_بوير_سينسور_بروتوبوف_بروتو_ينكود_ينكود_ريسبونس": "soil_power_sensor_protobuf.proto.encode.encode_response",
    "سويل_بوير_سينسور_بروتوبوف_بروتو_ينكود_ينكود_فيتوس_31_ميسوريمينت": "soil_power_sensor_protobuf.proto.encode.encode_phytos31_measurement",
    "سويل_بوير_سينسور_بروتوبوف_بروتو_ينكود_ينكود_وسير_كونفيجوراتيون": "soil_power_sensor_protobuf.proto.encode.encode_user_configuration",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_بلوتس_بلوت_ريسيدوالس": "soil_power_sensor_protobuf.calibrate.plots.plot_residuals",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_بلوتس_بلوت_ريسيدوالس_هيست": "soil_power_sensor_protobuf.calibrate.plots.plot_residuals_hist",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_بلوتس_بلوت_كاليب": "soil_power_sensor_protobuf.calibrate.plots.plot_calib",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_بلوتس_بلوت_ميسوريمينتس": "soil_power_sensor_protobuf.calibrate.plots.plot_measurements",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_بينج_SMU_بينج_سمو": "soil_power_sensor_protobuf.calibrate.PingSMU.ping_smu",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_بينج_SPS_سيريال_بينج": "soil_power_sensor_protobuf.calibrate.PingSPS.SerialPing",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_بينج_SPS_سيريال_بينج_أغلق": "soil_power_sensor_protobuf.calibrate.PingSPS.SerialPing.close",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_بينج_SPS_سيريال_بينج_بينج": "soil_power_sensor_protobuf.calibrate.PingSPS.SerialPing.ping",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_ريكوردير_LAN_كونترولير": "soil_power_sensor_protobuf.calibrate.recorder.LANController",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_ريكوردير_SMU_سيريال_كونترولير": "soil_power_sensor_protobuf.calibrate.recorder.SMUSerialController",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_ريكوردير_SMU_سيريال_كونترولير_جلب_فولتاج": "soil_power_sensor_protobuf.calibrate.recorder.SMUSerialController.get_voltage",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_ريكوردير_SMU_سيريال_كونترولير_جلب_كورينت": "soil_power_sensor_protobuf.calibrate.recorder.SMUSerialController.get_current",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_ريكوردير_SMU_سيريال_كونترولير_فرانج": "soil_power_sensor_protobuf.calibrate.recorder.SMUSerialController.vrange",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_ريكوردير_ريكوردير": "soil_power_sensor_protobuf.calibrate.recorder.Recorder",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_ريكوردير_ريكوردير_ريكورد_فولتاج": "soil_power_sensor_protobuf.calibrate.recorder.Recorder.record_voltage",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_ريكوردير_ريكوردير_ريكورد_كورينت": "soil_power_sensor_protobuf.calibrate.recorder.Recorder.record_current",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_ريكوردير_سمولان_كونترولير": "soil_power_sensor_protobuf.calibrate.recorder.SMULANController",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_ريكوردير_سمولان_كونترولير_جلب_فولتاج": "soil_power_sensor_protobuf.calibrate.recorder.SMULANController.get_voltage",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_ريكوردير_سمولان_كونترولير_جلب_كورينت": "soil_power_sensor_protobuf.calibrate.recorder.SMULANController.get_current",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_ريكوردير_سمولان_كونترولير_سيتوب_فولتاج": "soil_power_sensor_protobuf.calibrate.recorder.SMULANController.setup_voltage",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_ريكوردير_سمولان_كونترولير_سيتوب_كورينت": "soil_power_sensor_protobuf.calibrate.recorder.SMULANController.setup_current",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_ريكوردير_سمولان_كونترولير_فرانج": "soil_power_sensor_protobuf.calibrate.recorder.SMULANController.vrange",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_ريكوردير_سمولان_كونترولير_مدى_فهرسي": "soil_power_sensor_protobuf.calibrate.recorder.SMULANController.irange",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_ريكوردير_سويل_بوير_سينسور_كونترولير": "soil_power_sensor_protobuf.calibrate.recorder.SoilPowerSensorController",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_ريكوردير_سويل_بوير_سينسور_كونترولير_تشيك": "soil_power_sensor_protobuf.calibrate.recorder.SoilPowerSensorController.check",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_ريكوردير_سويل_بوير_سينسور_كونترولير_جلب_بوير": "soil_power_sensor_protobuf.calibrate.recorder.SoilPowerSensorController.get_power",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_ريكوردير_سيريال_كونترولير": "soil_power_sensor_protobuf.calibrate.recorder.SerialController",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_لينير_ريجريسيون_برينت_كويف": "soil_power_sensor_protobuf.calibrate.linear_regression.print_coef",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_لينير_ريجريسيون_برينت_نورم": "soil_power_sensor_protobuf.calibrate.linear_regression.print_norm",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_لينير_ريجريسيون_برينت_يفال": "soil_power_sensor_protobuf.calibrate.linear_regression.print_eval",
    "سويل_بوير_سينسور_بروتوبوف_كاليبرات_لينير_ريجريسيون_لينير_ريجريسيون": "soil_power_sensor_protobuf.calibrate.linear_regression.linear_regression",
    "سويل_بوير_سينسور_بروتوبوف_كلي_إنشاء_ديكود_بارسير": "soil_power_sensor_protobuf.cli.create_decode_parser",
    "سويل_بوير_سينسور_بروتوبوف_كلي_إنشاء_كاليب_بارسير": "soil_power_sensor_protobuf.cli.create_calib_parser",
    "سويل_بوير_سينسور_بروتوبوف_كلي_إنشاء_ينكود_بارسير": "soil_power_sensor_protobuf.cli.create_encode_parser",
    "سويل_بوير_سينسور_بروتوبوف_كلي_برينت_بايتات_ك": "soil_power_sensor_protobuf.cli.print_bytes_c",
    "سويل_بوير_سينسور_بروتوبوف_كلي_برينت_بيانات": "soil_power_sensor_protobuf.cli.print_data",
    "سويل_بوير_سينسور_بروتوبوف_كلي_ساف_كسف": "soil_power_sensor_protobuf.cli.save_csv",
    "سويل_بوير_سينسور_بروتوبوف_كلي_كاليبرات": "soil_power_sensor_protobuf.cli.calibrate",
    "سويل_بوير_سينسور_بروتوبوف_كلي_هاندل_ديكود_ريسبونس": "soil_power_sensor_protobuf.cli.handle_decode_response",
    "سويل_بوير_سينسور_بروتوبوف_كلي_هاندل_ديكود_ميسوريمينت": "soil_power_sensor_protobuf.cli.handle_decode_measurement",
    "سويل_بوير_سينسور_بروتوبوف_كلي_هاندل_ديكود_يسب_32_كوماند": "soil_power_sensor_protobuf.cli.handle_decode_esp32command",
    "سويل_بوير_سينسور_بروتوبوف_كلي_هاندل_ينكود_ريسبونس": "soil_power_sensor_protobuf.cli.handle_encode_response",
    "سويل_بوير_سينسور_بروتوبوف_كلي_هاندل_ينكود_ميسوريمينت_بوير": "soil_power_sensor_protobuf.cli.handle_encode_measurement_power",
    "سويل_بوير_سينسور_بروتوبوف_كلي_هاندل_ينكود_ميسوريمينت_تيروس_12": "soil_power_sensor_protobuf.cli.handle_encode_measurement_teros12",
    "سويل_بوير_سينسور_بروتوبوف_كلي_هاندل_ينكود_ميسوريمينت_فيتوس_31": "soil_power_sensor_protobuf.cli.handle_encode_measurement_phytos31",
    "سويل_بوير_سينسور_بروتوبوف_كلي_هاندل_ينكود_يسب_32_كوماند_باج": "soil_power_sensor_protobuf.cli.handle_encode_esp32command_page",
    "سويل_بوير_سينسور_بروتوبوف_كلي_هاندل_ينكود_يسب_32_كوماند_تيست": "soil_power_sensor_protobuf.cli.handle_encode_esp32command_test",
    "سويل_بوير_سينسور_بروتوبوف_كلي_هاندل_ينكود_يسب_32_كوماند_ويفي": "soil_power_sensor_protobuf.cli.handle_encode_esp32command_wifi",
    "سويل_بوير_سينسور_بروتوبوف_كلي_ينتري": "soil_power_sensor_protobuf.cli.entry",
}

SOIL_POWER_SENSOR_PROTOBUF_CONSTS = {
    "سويل_بوير_سينسور_بروتوبوف_بروتو_سويل_بوير_سينسور_ب_2_بمي280": "soil_power_sensor_protobuf.proto.soil_power_sensor_pb2.BME280",
}

IMPORT_MODULES = ['soil_power_sensor_protobuf', 'soil_power_sensor_protobuf.calibrate.PingSMU', 'soil_power_sensor_protobuf.calibrate.PingSPS', 'soil_power_sensor_protobuf.calibrate.linear_regression', 'soil_power_sensor_protobuf.calibrate.plots', 'soil_power_sensor_protobuf.calibrate.recorder', 'soil_power_sensor_protobuf.cli', 'soil_power_sensor_protobuf.config.adv_trace', 'soil_power_sensor_protobuf.config.user_config', 'soil_power_sensor_protobuf.proto.decode', 'soil_power_sensor_protobuf.proto.encode', 'soil_power_sensor_protobuf.proto.esp32', 'soil_power_sensor_protobuf.proto.soil_power_sensor_pb2']
IMPORT_CHECK = r"(?<![\w.])(?:soil_power_sensor_protobuf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SOIL_POWER_SENSOR_PROTOBUF_HELP = [
    "# soil_power_sensor_protobuf - مكتبة soil_power_sensor_protobuf للغة APL",
]

_SOIL_POWER_SENSOR_PROTOBUF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _soil_power_sensor_protobuf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SOIL_POWER_SENSOR_PROTOBUF_CONSTS:
        return SOIL_POWER_SENSOR_PROTOBUF_CONSTS[word]
    if word in SOIL_POWER_SENSOR_PROTOBUF_FUNCS:
        return SOIL_POWER_SENSOR_PROTOBUF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SOIL_POWER_SENSOR_PROTOBUF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SOIL_POWER_SENSOR_PROTOBUF_TOKEN.sub(_soil_power_sensor_protobuf_replace, text)
