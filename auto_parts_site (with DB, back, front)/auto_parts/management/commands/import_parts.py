from django.core.management.base import BaseCommand
from auto_parts.models import AutoPart

class Command(BaseCommand):
    help = 'Добавление автозапчастей в базу данных'

    def categorize_part(self, name, article):
        """Определяет категорию запчасти на основе названия и артикула"""
        name_lower = name.lower()
        article_prefix = article.split('-')[0] if '-' in article else ''
        
        if any(term in name_lower for term in ['двигател', 'помп', 'термостат', 'клапан', 'прокладка гбц']):
            return 'engine'
        elif any(term in name_lower for term in ['трансмисс', 'сцеплен', 'кпп', 'акпп']):
            return 'transmission'
        elif any(term in name_lower for term in ['тормоз', 'суппорт', 'барабан']):
            return 'brakes'
        elif any(term in name_lower for term in ['подвеск', 'амортизатор', 'пружин', 'стабилизатор']):
            return 'suspension'
        elif any(term in name_lower for term in ['электрик', 'датчик', 'катушка']):
            return 'electrical'
        elif any(term in name_lower for term in ['кузов', 'бампер', 'крыло', 'фара']):
            return 'body'
        
        # Определение по артикулу
        article_categories = {
            'ENG': 'engine',
            'TR': 'transmission',
            'BR': 'brakes',
            'SUS': 'suspension',
            'EL': 'electrical',
            'BOD': 'body'
        }
        return article_categories.get(article_prefix, 'engine')  # engine как категория по умолчанию

    def handle(self, *args, **kwargs):
        parts_data = [
            {"name": "Фильтр топливный", "article": "FT-1001", "car_models": "Toyota Corolla 2014-2019, Toyota Auris 2014-2018", "price": 3200, "is_analog": True, "manufacturer_article": "Mahle KL 145"},
            {"name": "Датчик давления масла", "article": "OPS-1002", "car_models": "VW Golf 2012-2020, VW Passat 2012-2019", "price": 2100, "is_analog": True, "manufacturer_article": "Hella 234 567"},
            {"name": "Подшипник колеса", "article": "WB-1003", "car_models": "Hyundai Solaris 2011-2017, Kia Rio 2011-2017", "price": 3800, "is_analog": True, "manufacturer_article": "SKF 123 456"},
            {"name": "Термостат", "article": "TH-1004", "car_models": "BMW 5 Series 2010-2016, BMW 7 Series 2012-2018", "price": 4500, "is_analog": True, "manufacturer_article": "Wahler 567 890"},
            {"name": "Прокладка ГБЦ", "article": "HG-1005", "car_models": "Audi A4 2012-2016, Audi A5 2012-2016", "price": 12500, "is_analog": True, "manufacturer_article": "Elring 678 901"},
            {"name": "Ремень ГРМ", "article": "TB-1006", "car_models": "Mercedes C-Class 2011-2018, E-Class 2012-2018", "price": 8900, "is_analog": True, "manufacturer_article": "Contitech 7PK 2345"},
            {"name": "Датчик ABS", "article": "ABS-1007", "car_models": "Toyota RAV4 2013-2018, Toyota Highlander 2014-2019", "price": 5200, "is_analog": True, "manufacturer_article": "Bosch 098 765 432"},
            {"name": "Комплект сцепления", "article": "CL-1008", "car_models": "Ford Focus 2012-2018, Ford Fiesta 2012-2019", "price": 14300, "is_analog": True, "manufacturer_article": "Luk 234 567"},
            {"name": "Амортизатор передний", "article": "SH-1009", "car_models": "Nissan Qashqai 2014-2021, Renault Kadjar 2015-2021", "price": 6700, "is_analog": True, "manufacturer_article": "KYB 456 789"},
            {"name": "Тормозной суппорт", "article": "SC-1010", "car_models": "Volkswagen Tiguan 2012-2017, Skoda Kodiaq 2017-2021", "price": 11200, "is_analog": True, "manufacturer_article": "TRW 567 890"},
            {"name": "Датчик кислорода", "article": "O2-1011", "car_models": "Mazda CX-5 2012-2017, Mazda 6 2012-2018", "price": 5900, "is_analog": True, "manufacturer_article": "NGK 234 567"},
            {"name": "Помпа водяная", "article": "WP-1012", "car_models": "Opel Astra 2012-2018, Opel Insignia 2013-2019", "price": 4500, "is_analog": True, "manufacturer_article": "Gates 123 456"},
            {"name": "Ролик генератора", "article": "GB-1013", "car_models": "Renault Duster 2012-2020, Nissan Terrano 2013-2020", "price": 1900, "is_analog": True, "manufacturer_article": "INA 234 567"},
            {"name": "Тяга рулевая", "article": "RT-1014", "car_models": "Kia Sportage 2010-2016, Hyundai Tucson 2010-2015", "price": 3200, "is_analog": True, "manufacturer_article": "Lemforder 789 012"},
            {"name": "Фильтр воздушный", "article": "AF-1015", "car_models": "Volvo XC60 2010-2017, Volvo XC90 2010-2015", "price": 1800, "is_analog": True, "manufacturer_article": "Mann C 30 123"},
            {"name": "Свеча зажигания", "article": "SP-1016", "car_models": "Peugeot 308 2013-2021, Citroen C4 2014-2020", "price": 750, "is_analog": True, "manufacturer_article": "Bosch 0 242 235 745"},
            {"name": "Трос сцепления", "article": "CL-1017", "car_models": "Toyota Land Cruiser 2008-2021, Lexus LX 2008-2021", "price": 4500, "is_analog": True, "manufacturer_article": "Aisin 123 456"},
            {"name": "Датчик распредвала", "article": "CPS-1018", "car_models": "Honda Civic 2012-2017, Honda HR-V 2013-2018", "price": 3800, "is_analog": True, "manufacturer_article": "Hitachi 345 678"},
            {"name": "Подушка двигателя", "article": "EM-1019", "car_models": "BMW 3 Series 2012-2019, BMW 4 Series 2013-2020", "price": 5100, "is_analog": True, "manufacturer_article": "Corteco 600 700"},
            {"name": "Шланг охлаждения", "article": "CH-1020", "car_models": "Mercedes-Benz E-Class 2010-2016, CLS 2011-2018", "price": 2900, "is_analog": False, "manufacturer_article": ""},
            {"name": "Компрессор ГУР", "article": "PS-1021", "car_models": "Land Rover Range Rover 2010-2017, Range Rover Sport 2010-2017", "price": 18700, "is_analog": True, "manufacturer_article": "ZF 234 567"},
            {"name": "Датчик скорости", "article": "VSS-1022", "car_models": "Skoda Octavia 2013-2020, VW Golf 2013-2020", "price": 2400, "is_analog": True, "manufacturer_article": "VDO 567 890"},
            {"name": "Термостат", "article": "TH-1023", "car_models": "Hyundai Santa Fe 2013-2018, Kia Sorento 2014-2019", "price": 3200, "is_analog": True, "manufacturer_article": "Valeo 345 678"},
            {"name": "Фильтр салона", "article": "CF-1024", "car_models": "Toyota Camry 2012-2017, Toyota Avalon 2013-2018", "price": 2100, "is_analog": True, "manufacturer_article": "Mann-Filter CU 23 123"},
            {"name": "Катушка зажигания", "article": "IGN-1025", "car_models": "Ford Mondeo 2012-2020, Ford Fusion 2013-2020", "price": 3900, "is_analog": True, "manufacturer_article": "Delphi 123 456"},
            {"name": "Тормозной барабан", "article": "BR-1026", "car_models": "Lada Granta 2011-2021, Lada Vesta 2015-2021", "price": 3200, "is_analog": True, "manufacturer_article": "TRW 678 901"},
            {"name": "Датчик детонации", "article": "KNK-1027", "car_models": "Subaru Outback 2010-2014, Subaru Legacy 2010-2014", "price": 4100, "is_analog": True, "manufacturer_article": "Denso 678 901"},
            {"name": "Пыльник ШРУСа", "article": "CVB-1028", "car_models": "Renault Logan 2014-2020, Sandero 2013-2020", "price": 1200, "is_analog": True, "manufacturer_article": "GKN 234 567"},
            {"name": "Клапан EGR", "article": "EGR-1029", "car_models": "BMW 320d 2010-2016, BMW 520d 2010-2017", "price": 8700, "is_analog": True, "manufacturer_article": "Pierburg 456 789"},
            {"name": "Ремень навесного оборудования", "article": "AB-1030", "car_models": "Mitsubishi Outlander 2010-2018, Pajero Sport 2010-2019", "price": 2100, "is_analog": True, "manufacturer_article": "Gates 6PK 3456"},
            {"name": "Датчик температуры", "article": "TEMP-1031", "car_models": "Audi Q5 2009-2017, Q7 2010-2018", "price": 1700, "is_analog": True, "manufacturer_article": "VDO 678 901"},
            {"name": "Подшипник ступицы", "article": "HB-1032", "car_models": "Nissan X-Trail 2014-2021, Nissan Pathfinder 2013-2021", "price": 6800, "is_analog": True, "manufacturer_article": "NSK 123 456"},
            {"name": "Прокладка выпускного коллектора", "article": "EM-1033", "car_models": "Volkswagen Passat 2011-2019, Skoda Superb 2011-2019", "price": 2900, "is_analog": True, "manufacturer_article": "Elring 789 012"},
            {"name": "Трос ручника", "article": "HB-1034", "car_models": "Toyota RAV4 2013-2018, Toyota Highlander 2014-2019", "price": 2300, "is_analog": True, "manufacturer_article": "Febi 901 234"},
            {"name": "Датчик АБС", "article": "ABS-1035", "car_models": "Mercedes-Benz GLC 2015-2020, GLE 2015-2020", "price": 6100, "is_analog": True, "manufacturer_article": "ATE 234 567"},
            {"name": "Крышка клапанов", "article": "VC-1036", "car_models": "Honda CR-V 2012-2017, Honda HR-V 2013-2018", "price": 4500, "is_analog": True, "manufacturer_article": "Stanley 123 456"},
            {"name": "Шланг ГУР", "article": "PS-1037", "car_models": "Lexus RX 2016-2021, NX 2016-2021", "price": 3400, "is_analog": False, "manufacturer_article": ""},
            {"name": "Фильтр масляный", "article": "OF-1038", "car_models": "Jeep Grand Cherokee 2011-2019, Wrangler 2011-2018", "price": 1500, "is_analog": True, "manufacturer_article": "Mann-Filter HU 123"},
            {"name": "Сайлентблок", "article": "SB-1039", "car_models": "Volkswagen Golf 2010-2017, Passat 2011-2018", "price": 1300, "is_analog": True, "manufacturer_article": "Lemforder 678 901"},
            {"name": "Датчик коленвала", "article": "CKP-1040", "car_models": "Peugeot 3008 2010-2016, 5008 2010-2016", "price": 3700, "is_analog": True, "manufacturer_article": "Valeo 567 890"},
            {"name": "Тяга стабилизатора", "article": "STB-1041", "car_models": "Hyundai Tucson 2016-2021, Kia Sportage 2016-2021", "price": 2800, "is_analog": True, "manufacturer_article": "TRW 789 012"},
            {"name": "Прокладка клапанной крышки", "article": "VGC-1042", "car_models": "BMW X5 2013-2019, X6 2014-2019", "price": 1900, "is_analog": True, "manufacturer_article": "Victor Reinz 456 789"},
            {"name": "Ролик натяжителя", "article": "TEN-1043", "car_models": "Toyota Corolla 2014-2019, Auris 2014-2018", "price": 2100, "is_analog": True, "manufacturer_article": "INA 456 789"},
            {"name": "Датчик положения дросселя", "article": "TPS-1044", "car_models": "Volvo S60 2010-2018, V60 2010-2018", "price": 2900, "is_analog": True, "manufacturer_article": "Bosch 456 789"},
            {"name": "Пыльник рулевой рейки", "article": "SRB-1045", "car_models": "Ford Focus 2011-2018, Fiesta 2011-2019", "price": 1500, "is_analog": True, "manufacturer_article": "Corteco 700 800"},
            {"name": "Топливный насос", "article": "FP-1046", "car_models": "Chevrolet Cruze 2012-2016, Orlando 2011-2018", "price": 8900, "is_analog": True, "manufacturer_article": "VDO 789 012"},
            {"name": "Свеча накала", "article": "GP-1047", "car_models": "Mercedes-Benz Vito 2010-2018, Viano 2010-2018", "price": 2200, "is_analog": True, "manufacturer_article": "Beru 234 567"},
            {"name": "Клапан адсорбера", "article": "EVAP-1048", "car_models": "Toyota Camry 2012-2017, Avalon 2013-2018", "price": 2500, "is_analog": True, "manufacturer_article": "Denso 789 012"},
            {"name": "Датчик фазы", "article": "VVT-1049", "car_models": "Nissan Qashqai 2014-2021, X-Trail 2015-2020", "price": 4100, "is_analog": True, "manufacturer_article": "Hitachi 567 890"},
            {"name": "Прокладка впускного коллектора", "article": "IM-1050", "car_models": "Audi A6 2011-2018, A7 2011-2018", "price": 3200, "is_analog": True, "manufacturer_article": "Elring 901 234"},
            {"name": "Кронштейн генератора", "article": "GEN-B-1051", "car_models": "Opel Astra 2012-2018, Insignia 2013-2019", "price": 2400, "is_analog": True, "manufacturer_article": "Hutchinson 456 789"},
            {"name": "Шланг интеркулера", "article": "IC-1052", "car_models": "BMW 335d 2010-2016, 535d 2010-2016", "price": 4500, "is_analog": False, "manufacturer_article": ""},
            {"name": "Датчик давления наддува", "article": "MAP-1053", "car_models": "Volkswagen Amarok 2010-2016, Transporter 2010-2015", "price": 3800, "is_analog": True, "manufacturer_article": "Siemens 234 567"},
            {"name": "Пыльник шаровой опоры", "article": "SB-B-1054", "car_models": "Kia Rio 2011-2017, Hyundai Solaris 2011-2017", "price": 1300, "is_analog": True, "manufacturer_article": "TRW 901 234"},
            {"name": "Клапан рециркуляции", "article": "EGR-1055", "car_models": "Ford Transit 2010-2014, Ranger 2011-2019", "price": 5200, "is_analog": True, "manufacturer_article": "Pierburg 567 890"},
            {"name": "Датчик положения распредвала", "article": "CMP-1056", "car_models": "Toyota Land Cruiser 2008-2021, Lexus LX 2008-2021", "price": 4600, "is_analog": True, "manufacturer_article": "Denso 901 234"},
            {"name": "Прокладка клапана PCV", "article": "PCV-1057", "car_models": "Mitsubishi Outlander 2010-2018, Pajero Sport 2010-2019", "price": 1100, "is_analog": True, "manufacturer_article": "Corteco 800 900"},
            {"name": "Кронштейн гидроусилителя", "article": "PS-B-1058", "car_models": "Nissan Pathfinder 2012-2019, Murano 2011-2018", "price": 2300, "is_analog": True, "manufacturer_article": "Febi 012 345"},
            {"name": "Датчик детонации 2", "article": "KNK-1059", "car_models": "Subaru Forester 2014-2018, Outback 2015-2019", "price": 3100, "is_analog": True, "manufacturer_article": "Hitachi 678 901"},
            {"name": "Фланец выхлопной", "article": "EXH-1060", "car_models": "BMW 320d 2010-2016, 520d 2010-2017", "price": 4900, "is_analog": True, "manufacturer_article": "Bosal 234 567"},
            {"name": "Кронштейн АКПП", "article": "TRN-B-1061", "car_models": "Hyundai Santa Fe 2013-2018, Kia Sorento 2014-2019", "price": 3200, "is_analog": True, "manufacturer_article": "Hutchinson 567 890"},
            {"name": "Датчик уровня масла", "article": "OLS-1062", "car_models": "Volkswagen Golf 2012-2020, Passat 2012-2019", "price": 2700, "is_analog": True, "manufacturer_article": "VDO 012 345"},
            {"name": "Пыльник амортизатора", "article": "SHK-B-1063", "car_models": "Toyota RAV4 2013-2018, Highlander 2014-2019", "price": 1200, "is_analog": True, "manufacturer_article": "KYB 567 890"},
            {"name": "Клапан продувки", "article": "PURGE-1064", "car_models": "Mercedes-Benz C-Class 2010-2014, E-Class 2010-2013", "price": 2400, "is_analog": True, "manufacturer_article": "Bosch 567 890"},
            {"name": "Датчик положения дросселя", "article": "TPS-1065", "car_models": "Audi Q5 2009-2017, Q7 2010-2018", "price": 3400, "is_analog": True, "manufacturer_article": "VDO 123 456"},
            {"name": "Прокладка турбины", "article": "TURB-G-1066", "car_models": "Volvo XC60 2010-2017, XC90 2010-2015", "price": 5800, "is_analog": True, "manufacturer_article": "Elring 012 345"},
            {"name": "Датчик педали тормоза", "article": "BPS-1067", "car_models": "Renault Duster 2012-2020, Nissan Terrano 2013-2020", "price": 2300, "is_analog": True, "manufacturer_article": "Hella 456 789"},
            {"name": "Ролик ремня ГРМ", "article": "TB-R-1068", "car_models": "Peugeot 3008 2010-2016, 5008 2010-2016", "price": 2600, "is_analog": True, "manufacturer_article": "INA 567 890"},
            {"name": "Клапан вентиляции", "article": "PCV-1069", "car_models": "BMW 320i 2010-2015, 520i 2010-2016", "price": 1900, "is_analog": True, "manufacturer_article": "Corteco 900 1000"},
            {"name": "Кронштейн помпы", "article": "WP-B-1070", "car_models": "Hyundai Tucson 2016-2021, Kia Sportage 2016-2021", "price": 1800, "is_analog": True, "manufacturer_article": "Febi 123 456"},
            {"name": "Датчик давления в шинах", "article": "TPMS-1071", "car_models": "Land Rover Range Rover 2010-2017, Sport 2010-2017", "price": 7200, "is_analog": True, "manufacturer_article": "Schrader 234 567"},
            {"name": "Пыльник ШРУСа внутреннего", "article": "CVB-I-1072", "car_models": "Nissan Qashqai 2014-2021, X-Trail 2015-2020", "price": 1300, "is_analog": True, "manufacturer_article": "GKN 345 678"},
            {"name": "Клапан холостого хода", "article": "IAC-1073", "car_models": "Toyota Corolla 2014-2019, Auris 2014-2018", "price": 2600, "is_analog": True, "manufacturer_article": "Denso 234 567"},
            {"name": "Датчик фазы", "article": "VVT-S-1074", "car_models": "Volkswagen Golf 2010-2017, Passat 2011-2018", "price": 3900, "is_analog": True, "manufacturer_article": "Hitachi 789 012"},
            {"name": "Кронштейн турбины", "article": "TURB-B-1075", "car_models": "Audi A6 3.0 TDI 2011-2018, A7 3.0 TDI 2011-2018", "price": 4800, "is_analog": True, "manufacturer_article": "Febi 234 567"},
            {"name": "Прокладка термостата", "article": "TH-G-1076", "car_models": "Mercedes-Benz C-Class 2010-2014, E-Class 2010-2013", "price": 1500, "is_analog": True, "manufacturer_article": "Elring 123 456"},
            {"name": "Датчик педали акселератора", "article": "APS-1077", "car_models": "BMW 1 Series 2010-2019, 2 Series 2013-2021", "price": 3200, "is_analog": True, "manufacturer_article": "Bosch 678 901"},
            {"name": "Клапан управления турбиной", "article": "WGV-1078", "car_models": "Volkswagen Touareg 2010-2018, Porsche Cayenne 2010-2017", "price": 4100, "is_analog": True, "manufacturer_article": "Pierburg 678 901"},
            {"name": "Пыльник рулевой тяги", "article": "TR-B-1079", "car_models": "Toyota Camry 2012-2017, Avalon 2013-2018", "price": 1100, "is_analog": True, "manufacturer_article": "Lemforder 678 901"},
            {"name": "Датчик температуры ОЖ", "article": "ECT-S-1080", "car_models": "Nissan Juke 2010-2019, Note 2010-2016", "price": 1700, "is_analog": True, "manufacturer_article": "VDO 567 890"},
            {"name": "Кронштейн компрессора кондиционера", "article": "AC-B-1081", "car_models": "Mitsubishi Outlander 2010-2018, Pajero Sport 2010-2019", "price": 5300, "is_analog": True, "manufacturer_article": "Denso 567 890"},
            {"name": "Прокладка масляного насоса", "article": "OP-G-1082", "car_models": "Hyundai Santa Fe 2013-2018, Kia Sorento 2014-2019", "price": 2200, "is_analog": True, "manufacturer_article": "Victor Reinz 567 890"},
            {"name": "Клапан рециркуляции", "article": "EGR-V-1083", "car_models": "Toyota Hilux 2011-2020, Fortuner 2015-2020", "price": 4900, "is_analog": True, "manufacturer_article": "Toyota 234 567"},
            {"name": "Датчик давления наддува", "article": "MAP-S-1084", "car_models": "Volvo S60 2010-2018, V60 2010-2018", "price": 3500, "is_analog": True, "manufacturer_article": "Siemens 345 678"},
            {"name": "Пыльник шаровой опоры", "article": "SB-B-1085", "car_models": "Renault Logan 2014-2020, Sandero 2013-2020", "price": 1200, "is_analog": True, "manufacturer_article": "TRW 567 890"},
            {"name": "Кронштейн интеркулера", "article": "IC-B-1086", "car_models": "BMW 535d 2010-2016, 335d 2010-2016", "price": 3100, "is_analog": False, "manufacturer_article": ""},
            {"name": "Датчик положения распредвала", "article": "CMP-S-1087", "car_models": "Honda CR-V 2012-2017, HR-V 2013-2018", "price": 3700, "is_analog": True, "manufacturer_article": "Hitachi 890 123"},
            {"name": "Прокладка клапана PCV", "article": "PCV-G-1088", "car_models": "Toyota RAV4 2013-2018, Highlander 2014-2019", "price": 1000, "is_analog": True, "manufacturer_article": "Corteco 1000 1100"},
            {"name": "Кронштейн гидроусилителя", "article": "PS-B-1089", "car_models": "Nissan X-Trail 2014-2021, Pathfinder 2013-2021", "price": 2400, "is_analog": True, "manufacturer_article": "Febi 345 678"},
            {"name": "Датчик детонации 2", "article": "KNK-S-1090", "car_models": "Mazda CX-5 2012-2017, CX-9 2013-2019", "price": 3300, "is_analog": True, "manufacturer_article": "Denso 678 901"},
            {"name": "Фланец выхлопной", "article": "EXH-1091", "car_models": "Audi Q5 2009-2017, Q7 2010-2018", "price": 4300, "is_analog": True, "manufacturer_article": "Bosal 345 678"},
            {"name": "Кронштейн АКПП", "article": "TRN-B-1092", "car_models": "Volkswagen Passat 2011-2019, Skoda Superb 2011-2019", "price": 2900, "is_analog": True, "manufacturer_article": "Hutchinson 678 901"},
            {"name": "Датчик уровня масла", "article": "OLS-1093", "car_models": "Peugeot 3008 2010-2016, 5008 2010-2016", "price": 2600, "is_analog": True, "manufacturer_article": "Valeo 678 901"},
            {"name": "Пыльник амортизатора", "article": "SHK-B-1094", "car_models": "Hyundai i30 2011-2017, Kia Ceed 2012-2018", "price": 1300, "is_analog": True, "manufacturer_article": "KYB 678 901"},
            {"name": "Клапан продувки", "article": "PURGE-1095", "car_models": "BMW 320d 2010-2016, 520d 2010-2017", "price": 2500, "is_analog": True, "manufacturer_article": "Pierburg 789 012"},
            {"name": "Датчик положения дросселя", "article": "TPS-1096", "car_models": "Land Rover Range Rover 2010-2017, Sport 2010-2017", "price": 3600, "is_analog": True, "manufacturer_article": "VDO 678 901"},
            {"name": "Прокладка турбины", "article": "TURB-G-1097", "car_models": "Mercedes-Benz E-Class 2010-2016, CLS 2011-2018", "price": 5900, "is_analog": True, "manufacturer_article": "Elring 234 567"},
            {"name": "Датчик педали тормоза", "article": "BPS-1098", "car_models": "Toyota Camry 2012-2017, Avalon 2013-2018", "price": 2400, "is_analog": True, "manufacturer_article": "Hella 567 890"},
            {"name": "Ролик ремня ГРМ", "article": "TB-R-1099", "car_models": "Volvo XC60 2010-2017, XC90 2010-2015", "price": 2800, "is_analog": True, "manufacturer_article": "INA 678 901"},
            {"name": "Клапан вентиляции", "article": "PCV-1100", "car_models": "Audi A4 2012-2016, A5 2012-2016", "price": 2000, "is_analog": True, "manufacturer_article": "Corteco 1100 1200"}
        ]
        
        for part_data in parts_data:
            category = self.categorize_part(part_data['name'], part_data['article'])
            part_data['category'] = category
            AutoPart.objects.create(**part_data)
            
        self.stdout.write(self.style.SUCCESS('Data imported successfully'))