Feature: Product search
  In order to find the correct automotive part
  As a customer using the AutoParts Assistant API
  I want to search products and receive meaningful results

  Scenario: Search by valid term and category
    Given the catalog contains brake pad products
    When I search for "brake pad" in category "brakes"
    Then the API should return status code 200
    And the response should contain at least one product
    And each product should belong to category "brakes"

  Scenario: Search without query
    Given the search endpoint is available
    When I submit a search request without "query"
    Then the API should return status code 400
    And the error should explain that "query" is required

  Scenario: Search with unsupported limit
    Given the search endpoint is available
    When I submit a search request with limit 25
    Then the API should return status code 400
    And the error should explain the accepted limit range
