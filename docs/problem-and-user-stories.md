# Problem Statement and User Stories

## Problem statement

Online shoppers placing a shared order may fall below the store's minimum order value or split delivery charges unevenly when creating or changing an order. The group order scenario requires at least 100 SAR; an order of 99 SAR must not proceed as ready. The goal is zero orders below 100 SAR proceeding as ready.

### Problem statement components

- **User:** Online shoppers who place a shared order.
- **Problem:** A group may not meet the store minimum, and delivery charges may be split unevenly.
- **When and where:** When creating or changing a group order at an online store.
- **Evidence:** An order total of 99 SAR is below the scenario's 100 SAR minimum and therefore must not be marked ready.
- **Measurable goal:** Zero orders below 100 SAR proceed as ready.

## User stories and acceptance criteria

### Story 1: Accept an eligible order

As a shopper, I want to check my group order so that I know it meets the rules.

- **Given** an order has 6 people and a total of 100 SAR
- **When** I check whether the order can be created
- **Then** the order is accepted

### Story 2: Reject an ineligible order

As a shopper, I want an invalid order rejected so that I avoid placing an incorrect order.

- **Given** an order has 7 people and a total of 100 SAR
- **When** I check whether the order can be created
- **Then** the order is rejected

### Story 3: Put an order on hold

As a group member, I want the order status updated when someone leaves so that we do not place an order below the minimum.

- **Given** the order total drops to 99 SAR after someone leaves
- **When** I check the new total
- **Then** the order is on hold
