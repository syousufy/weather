import xmltodict

class Helpers:
    """
    General helper methods for data processing, validation, etc.
    """
    @staticmethod
    def parse_xml_to_dict(xml_string):
        """
        Converts an XML string into a Python dictionary.
        """
        try:
            parsed_dict = xmltodict.parse(xml_string)
            return parsed_dict
        except Exception as e:
            raise ValueError(f"Failed to parse XML: {e}")

    @staticmethod
    def extract_weather_conditions(parsed_data):
        """
        Extracts specific weather condition list from the parsed XML dictionary.
        This is customized to the structure of https://www.weatherapi.com/docs/weather_conditions.xml
        """
        # Based on typical XML structures from weatherapi conditions API
        # Example root could be <forecast> or <root> etc. Wait, let's explore it dynamically.
        # It typically returns a root element containing a list of <condition> items.
        # E.g. <conditions><condition>...</condition></conditions>
        
        # We will attempt to find the list of conditions
        try:
            # The actual API returns a root <DATA> with multiple <ROW> elements
            if 'DATA' in parsed_data and 'ROW' in parsed_data['DATA']:
                rows = parsed_data['DATA']['ROW']
                if isinstance(rows, list):
                    return rows
                else:
                    return [rows]
            
            # Dynamic fallback
            for key, value in parsed_data.items():
                if isinstance(value, dict):
                    # Check common condition keys
                    for expected_key in ['condition', 'ROW', 'row', 'conditions']:
                        if expected_key in value:
                            condition_data = value[expected_key]
                            if isinstance(condition_data, list):
                                return condition_data
                            else:
                                return [condition_data]
            
            # Final fallback
            return [parsed_data]
            
        except Exception as e:
            raise ValueError(f"Unexpected XML structure. Error: {e}")
