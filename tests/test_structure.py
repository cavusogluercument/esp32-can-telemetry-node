import unittest
from pathlib import Path
import re
ROOT = Path(__file__).resolve().parents[1]
class StructureTests(unittest.TestCase):
    def test_required_files(self):
        for path in ['firmware/CMakeLists.txt','firmware/main/CMakeLists.txt','firmware/main/main.c','firmware/sdkconfig.defaults','docs/REQUIREMENTS.md','protocol/CAN_PROTOCOL.md']:
            self.assertTrue((ROOT/path).is_file(), path)
    def test_config(self):
        config = (ROOT/'firmware/components/project_config/include/project_config.h').read_text()
        values = dict(re.findall(r'^#define (APP_\w+) (\w+)$', config, re.M))
        expected = {'APP_CAN_BITRATE':500000,'APP_PERIOD_MS':1000,'APP_CAN_TX_GPIO':5,'APP_CAN_RX_GPIO':4,'APP_I2C_SDA_GPIO':21,'APP_I2C_SCL_GPIO':22,'APP_BME280_ADDRESS':0x76,'APP_CAN_ENV_ID':0x100,'APP_CAN_ADC_ID':0x101,'APP_CAN_HEARTBEAT_ID':0x110,'APP_CAN_DIAG_ID':0x120,'APP_CAN_DLC':8}
        for key,value in expected.items():
            self.assertEqual(int(values[key],0),value,key)
    def test_reserved_components(self):
        for name in ['can_driver','bme280','adc_driver','telemetry','diagnostics','system_manager']:
            self.assertTrue((ROOT/'firmware/components'/name/'README.md').is_file())
if __name__ == '__main__':
    unittest.main()
