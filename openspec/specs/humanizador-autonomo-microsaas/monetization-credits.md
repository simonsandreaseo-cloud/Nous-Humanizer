# Monetization & Credits Specification

## Purpose

This domain manages the economic aspect of the MicroSaaS, ensuring that users pay for the resources they consume and that credit balances are handled securely.

## Requirements

### Requirement: Credit-Based Access Control

The system MUST validate and deduct credits before allowing a humanization job to start.

#### Scenario: Sufficient Credits

- GIVEN a user has 100 credits
- WHEN the user starts a job that costs 20 credits (based on document length)
- THEN the system SHALL deduct 20 credits from the user's balance
- AND allow the job to transition from `pending` to `parsing`

#### Scenario: Insufficient Credits

- GIVEN a user has 5 credits
- WHEN the user starts a job that costs 20 credits
- THEN the system MUST reject the job creation
- AND return an error "Insufficient credits. Please top up your account to continue."

### Requirement: Stripe Integration and Credit Accrual

The system MUST synchronize payments made via Stripe with the user's credit balance in the database.

#### Scenario: Successful Credit Purchase

- GIVEN a user selects a credit package and completes the Stripe Checkout process
- WHEN Stripe sends a `checkout.session.completed` webhook event
- THEN the system SHALL verify the webhook signature
- AND increment the user's credit balance by the amount specified in the payment metadata
- AND record the transaction in the `credit_transactions` table

#### Scenario: Failed Payment

- GIVEN a user attempts a purchase but the payment fails
- WHEN the payment is rejected by the gateway
- THEN the system MUST NOT update the user's credit balance
- AND the user SHALL be notified of the payment failure via the Stripe UI
