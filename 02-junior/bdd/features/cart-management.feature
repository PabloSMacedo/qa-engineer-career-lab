Feature: Cart management
  In order to prepare a purchase
  As a customer using the AutoParts Assistant API
  I want to add valid products to my cart only when business rules allow it

  Scenario: Add valid product to cart
    Given product "BP-1001" exists with available stock
    When I add product "BP-1001" with quantity 1 to cart "CART-9001"
    Then the API should return status code 201
    And the cart status should be "item_added"
    And the subtotal should be greater than zero

  Scenario: Add product with invalid quantity
    Given product "BP-1001" exists with available stock
    When I add product "BP-1001" with quantity 0 to cart "CART-9001"
    Then the API should return status code 400
    And the error should explain that quantity must be greater than zero

  Scenario: Add out-of-stock product to cart
    Given product "OF-9001" exists without stock
    When I add product "OF-9001" with quantity 1 to cart "CART-9001"
    Then the API should return status code 409
    And the error should explain that the item is out of stock
