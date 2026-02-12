import pytest
import requests
from excel_reader import ExcelReader


class TestRestCountriesAPI:
    """API Automation for REST Countries API"""
    
    @pytest.fixture(scope="class")
    def excel_data(self):
        """Fixture to load test data from Excel"""
        reader = ExcelReader("api_test_data.xlsx")
        data = reader.get_test_data()
        reader.close()
        return data
    
    def test_api_with_excel_data(self, excel_data):
        """Test API using data from Excel sheet"""
        
        for test_case in excel_data:
            test_id = test_case.get("TestCase")
            subregion = test_case.get("Subregion")
            expected_status = test_case.get("ExpectedStatus")
            
            print(f"\n{'='*60}")
            print(f"Executing: {test_id} - Subregion: {subregion}")
            print(f"{'='*60}")
            
            # Make GET request
            url = f"https://restcountries.com/v3.1/subregion/{subregion}"
            response = requests.get(url)
            
            # Assertions
            print(f"✓ URL: {url}")
            print(f"✓ Status Code: {response.status_code}")
            assert response.status_code == expected_status, \
                f"Expected status {expected_status}, but got {response.status_code}"
            
            # Validate response is JSON
            response_data = response.json()
            assert isinstance(response_data, list), "Response should be a list"
            
            # Validate countries are returned
            country_count = len(response_data)
            print(f"✓ Countries found: {country_count}")
            assert country_count > 0, "No countries found in response"
            
            # Display first 3 countries
            print(f"✓ Sample countries:")
            for i, country in enumerate(response_data[:3], 1):
                country_name = country.get("name", {}).get("common", "Unknown")
                capital = country.get("capital", ["N/A"])[0] if country.get("capital") else "N/A"
                population = country.get("population", "N/A")
                print(f"   {i}. {country_name} - Capital: {capital}, Population: {population:,}")
            
            # Validate required fields in response
            for country in response_data:
                assert "name" in country, "Country name missing"
                assert "cca2" in country, "Country code missing"
                assert "region" in country, "Region missing"
            
            print(f"✓ {test_id} PASSED\n")
    
    def test_northern_europe_specific(self):
        """Specific test for Northern Europe as per requirement"""
        
        print(f"\n{'='*60}")
        print("Testing: Northern Europe Subregion")
        print(f"{'='*60}")
        
        url = "https://restcountries.com/v3.1/subregion/Northern Europe"
        response = requests.get(url)
        
        # Assertions
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        print(f"✓ Status Code: {response.status_code}")
        
        response_data = response.json()
        
        # Validate response structure
        assert isinstance(response_data, list), "Response should be a list"
        assert len(response_data) > 0, "No countries found"
        
        print(f"✓ Total countries in Northern Europe: {len(response_data)}")
        
        # Validate and display all countries
        print(f"✓ Countries in Northern Europe:")
        for i, country in enumerate(response_data, 1):
            name = country.get("name", {}).get("common", "Unknown")
            capital = country.get("capital", ["N/A"])[0] if country.get("capital") else "N/A"
            population = country.get("population", 0)
            area = country.get("area", 0)
            
            print(f"   {i}. {name}")
            print(f"      Capital: {capital}")
            print(f"      Population: {population:,}")
            print(f"      Area: {area:,} km²")
            
            # Assertions for each country
            assert country.get("region") == "Europe", f"{name} should be in Europe region"
            assert country.get("subregion") == "Northern Europe", \
                f"{name} should be in Northern Europe subregion"
        
        print(f"\n✓ Northern Europe test PASSED")
    
    def test_invalid_subregion(self):
        """Test with invalid subregion - negative scenario"""
        
        print(f"\n{'='*60}")
        print("Testing: Invalid Subregion")
        print(f"{'='*60}")
        
        url = "https://restcountries.com/v3.1/subregion/InvalidRegion12345"
        response = requests.get(url)
        
        print(f"✓ URL: {url}")
        print(f"✓ Status Code: {response.status_code}")
        
        # For invalid subregion, API should return 404
        assert response.status_code == 404, \
            f"Expected 404 for invalid subregion, got {response.status_code}"
        
        print(f"✓ Invalid subregion test PASSED")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"])