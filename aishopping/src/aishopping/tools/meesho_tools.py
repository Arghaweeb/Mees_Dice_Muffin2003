# Custom Tools for Shopper's Crew
# src/agenticshopping/tools/meesho_tools.py

from crewai.tools import BaseTool
from typing import Type, Dict, List, Any, Optional
from pydantic import BaseModel, Field
import json
import random
from datetime import datetime, timedelta

# ============================================================================
# TOOL INPUT SCHEMAS
# ============================================================================

class ProductSearchInput(BaseModel):
    """Input schema for product search"""
    query: str = Field(..., description="Search query for products")
    min_price: Optional[float] = Field(None, description="Minimum price filter")
    max_price: Optional[float] = Field(None, description="Maximum price filter")
    category: Optional[str] = Field(None, description="Product category")
    sort_by: Optional[str] = Field("relevance", description="Sort criteria: relevance, price, rating")

class QualityAnalysisInput(BaseModel):
    """Input schema for quality analysis"""
    product_id: str = Field(..., description="Product ID to analyze")
    deep_analysis: Optional[bool] = Field(False, description="Perform deep analysis including review mining")

class OrderTrackingInput(BaseModel):
    """Input schema for order tracking"""
    order_id: str = Field(..., description="Order ID to track")

class ReturnProcessingInput(BaseModel):
    """Input schema for return processing"""
    order_id: str = Field(..., description="Order ID for return")
    reason: str = Field(..., description="Reason for return")
    refund_mode: Optional[str] = Field("original", description="Refund mode: original, credits, exchange")

class SellerAnalyticsInput(BaseModel):
    """Input schema for seller analytics"""
    seller_id: str = Field(..., description="Seller ID for analytics")
    period: Optional[str] = Field("7days", description="Analytics period: today, 7days, 30days")

class CustomerPreferenceInput(BaseModel):
    """Input schema for customer preferences"""
    customer_id: Optional[str] = Field(None, description="Customer ID for preference lookup")

# ============================================================================
# TOOL IMPLEMENTATIONS
# ============================================================================

class ProductSearchTool(BaseTool):
    name: str = "product_search"
    description: str = (
        "Search Meesho's product database with filters for price, category, and sorting. "
        "Returns relevant products with details like price, ratings, seller info, and quality scores."
    )
    args_schema: Type[BaseModel] = ProductSearchInput

    def _run(self, query: str, min_price: float = None, max_price: float = None, 
             category: str = None, sort_by: str = "relevance") -> str:
        """Execute product search"""
        
        # Simulated product database
        products = [
            {
                "id": "MEEP001",
                "name": "Silk Saree - Wedding Collection",
                "description": "Premium silk saree perfect for weddings and special occasions",
                "price": 1899,
                "original_price": 4999,
                "discount": "62%",
                "category": "Women's Ethnic Wear",
                "subcategory": "Sarees",
                "seller": {
                    "id": "SELLER123",
                    "name": "Fashion Hub",
                    "rating": 4.5,
                    "total_products": 342,
                    "response_time": "2 hours"
                },
                "quality_metrics": {
                    "quality_score": 94,
                    "return_rate": 12,
                    "reviews_count": 2341,
                    "rating": 4.5
                },
                "delivery": {
                    "estimated_days": 3,
                    "free_delivery": True,
                    "cod_available": True
                },
                "tags": ["wedding", "silk", "traditional", "premium", "festive"]
            },
            {
                "id": "MEEP002",
                "name": "Cotton Kurti Set - Office Wear",
                "description": "Comfortable cotton kurti set ideal for office and casual wear",
                "price": 599,
                "original_price": 1299,
                "discount": "54%",
                "category": "Women's Ethnic Wear",
                "subcategory": "Kurta Sets",
                "seller": {
                    "id": "SELLER456",
                    "name": "Daily Fashion",
                    "rating": 4.3,
                    "total_products": 567,
                    "response_time": "1 hour"
                },
                "quality_metrics": {
                    "quality_score": 88,
                    "return_rate": 8,
                    "reviews_count": 5123,
                    "rating": 4.3
                },
                "delivery": {
                    "estimated_days": 2,
                    "free_delivery": True,
                    "cod_available": True
                },
                "tags": ["office", "cotton", "casual", "comfortable", "daily wear"]
            },
            {
                "id": "MEEP003",
                "name": "Kids Party Dress - Designer",
                "description": "Beautiful designer dress for kids' parties and celebrations",
                "price": 799,
                "original_price": 1999,
                "discount": "60%",
                "category": "Kids Fashion",
                "subcategory": "Girls Dresses",
                "seller": {
                    "id": "SELLER789",
                    "name": "Little Stars",
                    "rating": 4.6,
                    "total_products": 234,
                    "response_time": "3 hours"
                },
                "quality_metrics": {
                    "quality_score": 91,
                    "return_rate": 15,
                    "reviews_count": 892,
                    "rating": 4.6
                },
                "delivery": {
                    "estimated_days": 4,
                    "free_delivery": False,
                    "cod_available": True
                },
                "tags": ["party", "kids", "designer", "festive", "celebration"]
            },
            {
                "id": "MEEP004",
                "name": "Men's Casual T-Shirt Pack",
                "description": "Pack of 3 comfortable cotton t-shirts for daily wear",
                "price": 449,
                "original_price": 999,
                "discount": "55%",
                "category": "Men's Fashion",
                "subcategory": "T-Shirts",
                "seller": {
                    "id": "SELLER321",
                    "name": "Men's Style",
                    "rating": 4.2,
                    "total_products": 456,
                    "response_time": "4 hours"
                },
                "quality_metrics": {
                    "quality_score": 85,
                    "return_rate": 10,
                    "reviews_count": 3421,
                    "rating": 4.2
                },
                "delivery": {
                    "estimated_days": 3,
                    "free_delivery": True,
                    "cod_available": True
                },
                "tags": ["casual", "cotton", "daily wear", "pack", "comfortable"]
            },
            {
                "id": "MEEP005",
                "name": "Oversized Anime Graphic T-Shirt",
                "description": "Trendy oversized cotton t-shirt with anime graphics, perfect for casual wear",
                "price": 749,
                "original_price": 1499,
                "discount": "50%",
                "category": "Men's Fashion",
                "subcategory": "T-Shirts",
                "seller": {
                    "id": "SELLER654",
                    "name": "Otaku Fashion",
                    "rating": 4.7,
                    "total_products": 128,
                    "response_time": "1 hour"
                },
                "quality_metrics": {
                    "quality_score": 92,
                    "return_rate": 5,
                    "reviews_count": 1423,
                    "rating": 4.7
                },
                "delivery": {
                    "estimated_days": 3,
                    "free_delivery": True,
                    "cod_available": True
                },
                "tags": ["oversized", "anime", "graphic", "tshirt", "casual", "trendy"]
            }

        ]
        
        # Filter products based on search criteria
        results = []
        query_lower = query.lower()
        
        for product in products:
            # Check if query matches
            if any(word in query_lower for word in [tag.lower() for tag in product["tags"]]) or \
               any(word in product["name"].lower() for word in query_lower.split()) or \
               any(word in product["description"].lower() for word in query_lower.split()):
                
                # Apply price filters
                if min_price and product["price"] < min_price:
                    continue
                if max_price and product["price"] > max_price:
                    continue
                
                # Apply category filter
                if category and category.lower() not in product["category"].lower():
                    continue
                
                # Calculate match score
                match_score = self._calculate_match_score(query_lower, product)
                product["match_score"] = match_score
                
                results.append(product)
        
        # Sort results
        if sort_by == "price":
            results.sort(key=lambda x: x["price"])
        elif sort_by == "rating":
            results.sort(key=lambda x: x["quality_metrics"]["rating"], reverse=True)
        else:  # relevance
            results.sort(key=lambda x: x.get("match_score", 0), reverse=True)
        
        # Return top results
        top_results = results[:10]
        
        return json.dumps({
            "status": "success",
            "total_results": len(results),
            "displayed_results": len(top_results),
            "products": top_results,
            "search_metadata": {
                "query": query,
                "filters_applied": {
                    "min_price": min_price,
                    "max_price": max_price,
                    "category": category,
                    "sort_by": sort_by
                }
            }
        }, indent=2)
    
    def _calculate_match_score(self, query: str, product: Dict) -> int:
        """Calculate relevance match score"""
        score = 0
        query_words = query.split()
        
        # Check title match
        for word in query_words:
            if word in product["name"].lower():
                score += 30
        
        # Check tag match
        for word in query_words:
            if any(word in tag.lower() for tag in product["tags"]):
                score += 20
        
        # Check description match
        for word in query_words:
            if word in product["description"].lower():
                score += 10
        
        # Boost for quality
        score += product["quality_metrics"]["quality_score"] * 0.5
        
        # Boost for ratings
        score += product["quality_metrics"]["rating"] * 10
        
        return min(score, 100)  # Cap at 100


class QualityAnalysisTool(BaseTool):
    name: str = "quality_analysis"
    description: str = (
        "Analyze product quality using seller metrics, return rates, review sentiment, "
        "and customer feedback. Provides trust scores and specific warnings."
    )
    args_schema: Type[BaseModel] = QualityAnalysisInput

    def _run(self, product_id: str, deep_analysis: bool = False) -> str:
        """Perform quality analysis on a product"""
        
        # Simulated quality analysis
        analysis = {
            "product_id": product_id,
            "analysis_timestamp": datetime.now().isoformat(),
            "quality_metrics": {
                "overall_score": random.randint(75, 95),
                "seller_trust_score": random.randint(80, 95),
                "authenticity_confidence": random.randint(85, 98)
            },
            "seller_analysis": {
                "rating": round(random.uniform(4.0, 4.9), 1),
                "total_sales": random.randint(500, 5000),
                "account_age_days": random.randint(90, 1000),
                "response_rate": f"{random.randint(85, 99)}%",
                "ship_on_time_rate": f"{random.randint(90, 99)}%"
            },
            "review_sentiment": {
                "total_reviews": random.randint(100, 5000),
                "positive": random.randint(65, 85),
                "neutral": random.randint(10, 20),
                "negative": random.randint(5, 15),
                "verified_purchases": random.randint(70, 95)
            },
            "return_analysis": {
                "return_rate": round(random.uniform(5, 20), 1),
                "main_return_reasons": [
                    {"reason": "Size mismatch", "percentage": 35},
                    {"reason": "Color variation", "percentage": 25},
                    {"reason": "Quality issue", "percentage": 20},
                    {"reason": "Not as described", "percentage": 20}
                ]
            },
            "size_fit_analysis": {
                "runs": random.choice(["true_to_size", "small", "large"]),
                "confidence": f"{random.randint(70, 95)}%",
                "based_on_reviews": random.randint(50, 500)
            },
            "quality_indicators": {
                "material_quality": random.choice(["Excellent", "Good", "Average"]),
                "stitching_quality": random.choice(["Strong", "Good", "Average"]),
                "color_accuracy": random.choice(["Accurate", "Slight variation", "Good"]),
                "packaging": random.choice(["Premium", "Good", "Basic"])
            }
        }
        
        # Add insights and warnings
        insights = []
        warnings = []
        
        if analysis["return_analysis"]["return_rate"] > 15:
            warnings.append("⚠️ Higher than average return rate")
        
        if analysis["size_fit_analysis"]["runs"] != "true_to_size":
            warnings.append(f"📏 Product runs {analysis['size_fit_analysis']['runs']}")
        
        if analysis["review_sentiment"]["negative"] > 10:
            warnings.append("⚠️ Notable negative feedback pattern")
        
        if analysis["seller_analysis"]["rating"] >= 4.5:
            insights.append("✅ Highly rated seller")
        
        if analysis["review_sentiment"]["verified_purchases"] > 80:
            insights.append("✅ High percentage of verified reviews")
        
        if analysis["seller_analysis"]["ship_on_time_rate"] > "95%":
            insights.append("✅ Excellent shipping record")
        
        analysis["insights"] = insights
        analysis["warnings"] = warnings
        
        # Generate recommendation
        if analysis["quality_metrics"]["overall_score"] > 85:
            analysis["recommendation"] = "HIGHLY RECOMMENDED"
            analysis["confidence"] = "High"
        elif analysis["quality_metrics"]["overall_score"] > 70:
            analysis["recommendation"] = "RECOMMENDED WITH CAUTION"
            analysis["confidence"] = "Medium"
        else:
            analysis["recommendation"] = "REVIEW CAREFULLY BEFORE PURCHASE"
            analysis["confidence"] = "Low"
        
        return json.dumps(analysis, indent=2)


class OrderManagementTool(BaseTool):
    name: str = "order_management"
    description: str = (
        "Track orders, process returns, handle refunds, and manage all post-purchase operations. "
        "Provides real-time order status and automated resolution options."
    )
    args_schema: Type[BaseModel] = OrderTrackingInput

    def _run(self, order_id: str) -> str:
        """Track and manage orders"""
        
        # Simulated order tracking
        statuses = ["Confirmed", "Packed", "Shipped", "In Transit", "Out for Delivery"]
        current_status = random.choice(statuses)
        
        tracking_info = {
            "order_id": order_id,
            "status": current_status,
            "order_date": (datetime.now() - timedelta(days=random.randint(1, 5))).isoformat(),
            "expected_delivery": (datetime.now() + timedelta(days=random.randint(1, 3))).isoformat(),
            "tracking_details": {
                "current_location": random.choice([
                    "Mumbai Distribution Center",
                    "Delhi Hub",
                    "Local Delivery Center",
                    "In Transit to Your City"
                ]),
                "last_update": datetime.now().isoformat(),
                "delivery_partner": random.choice(["Delhivery", "Ecom Express", "BlueDart"]),
                "tracking_number": f"TRK{random.randint(100000, 999999)}"
            },
            "order_items": [
                {
                    "product_name": "Cotton Kurti Set",
                    "quantity": 1,
                    "price": 599,
                    "status": current_status
                }
            ],
            "payment_info": {
                "method": random.choice(["UPI", "Card", "COD", "Wallet"]),
                "status": "Paid" if current_status != "Out for Delivery" else "Pending",
                "amount": 599
            },
            "support_options": {
                "can_cancel": current_status in ["Confirmed", "Packed"],
                "can_return": current_status == "Delivered",
                "can_track": True,
                "can_contact_delivery": current_status in ["Shipped", "In Transit", "Out for Delivery"]
            }
        }
        
        # Add timeline events
        tracking_info["timeline"] = []
        for i, status in enumerate(statuses):
            if statuses.index(current_status) >= i:
                tracking_info["timeline"].append({
                    "status": status,
                    "timestamp": (datetime.now() - timedelta(days=len(statuses)-i-1)).isoformat(),
                    "completed": True
                })
            else:
                tracking_info["timeline"].append({
                    "status": status,
                    "timestamp": None,
                    "completed": False
                })
        
        return json.dumps(tracking_info, indent=2)


class ReturnProcessingTool(BaseTool):
    name: str = "return_processing"
    description: str = (
        "Process return requests, schedule pickups, calculate refunds, and provide return instructions. "
        "Handles the complete return journey from initiation to refund."
    )
    args_schema: Type[BaseModel] = ReturnProcessingInput

    def _run(self, order_id: str, reason: str, refund_mode: str = "original") -> str:
        """Process return request"""
        
        return_info = {
            "return_id": f"RET{order_id}",
            "order_id": order_id,
            "return_status": "Approved",
            "reason": reason,
            "return_eligibility": {
                "eligible": True,
                "return_window": "7 days",
                "days_remaining": random.randint(1, 7)
            },
            "pickup_details": {
                "scheduled": True,
                "pickup_date": (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d"),
                "pickup_slot": "10:00 AM - 12:00 PM",
                "pickup_address": "Registered address",
                "pickup_partner": "Delhivery"
            },
            "refund_details": {
                "mode": refund_mode,
                "amount": 599,
                "processing_time": "24-48 hours after pickup",
                "breakdown": {
                    "product_amount": 599,
                    "delivery_charges": 0,
                    "total_refund": 599
                }
            },
            "instructions": [
                "Keep the product in original packaging",
                "Include all accessories and tags",
                "Keep invoice copy ready",
                "Hand over to pickup executive"
            ],
            "alternative_options": {
                "exchange_available": True,
                "store_credit_bonus": "Get extra 10% as store credits",
                "similar_products": ["MEEP005", "MEEP006", "MEEP007"]
            },
            "contact_support": {
                "phone": "1800-XXX-XXXX",
                "email": "support@meesho.com",
                "chat": "Available 24/7"
            }
        }
        
        return json.dumps(return_info, indent=2)


class SellerAnalyticsTool(BaseTool):
    name: str = "seller_analytics"
    description: str = (
        "Generate comprehensive seller analytics including performance metrics, demand forecasts, "
        "pricing recommendations, and growth opportunities."
    )
    args_schema: Type[BaseModel] = SellerAnalyticsInput

    def _run(self, seller_id: str, period: str = "7days") -> str:
        """Generate seller analytics and insights"""
        
        # Calculate date range
        if period == "today":
            days = 1
        elif period == "30days":
            days = 30
        else:  # 7days
            days = 7
        
        analytics = {
            "seller_id": seller_id,
            "period": period,
            "generated_at": datetime.now().isoformat(),
            "performance_metrics": {
                "revenue": {
                    "total": random.randint(10000, 100000),
                    "growth": f"+{random.randint(10, 50)}%",
                    "daily_average": random.randint(1000, 5000)
                },
                "orders": {
                    "total": random.randint(50, 500),
                    "completed": random.randint(45, 480),
                    "cancelled": random.randint(2, 20),
                    "returned": random.randint(5, 50)
                },
                "products": {
                    "total_listed": random.randint(50, 500),
                    "active": random.randint(40, 450),
                    "out_of_stock": random.randint(5, 50),
                    "top_performers": ["PROD123", "PROD456", "PROD789"]
                }
            },
            "quality_metrics": {
                "seller_rating": round(random.uniform(4.0, 4.9), 1),
                "return_rate": f"{random.randint(5, 15)}%",
                "customer_satisfaction": f"{random.randint(85, 98)}%",
                "response_time": f"{random.randint(1, 4)} hours"
            },
            "demand_forecast": {
                "next_7_days": {
                    "expected_orders": random.randint(100, 300),
                    "trending_categories": ["Ethnic Wear", "Home Decor", "Kids Fashion"],
                    "recommended_stock": {
                        "Sarees": "+30%",
                        "Kurtis": "+45%",
                        "Lehengas": "+60%"
                    }
                },
                "seasonal_trends": {
                    "upcoming_events": ["Diwali", "Wedding Season"],
                    "preparation_tips": [
                        "Stock festive collection",
                        "Update product photos",
                        "Competitive pricing"
                    ]
                }
            },
            "pricing_insights": {
                "competitive_position": "Below Market Average",
                "recommended_adjustments": [
                    {"product": "Silk Sarees", "current": 1899, "recommended": 2199, "reason": "Below competitor average"},
                    {"product": "Cotton Kurtis", "current": 599, "recommended": 549, "reason": "Increase volume"}
                ]
            },
            "growth_opportunities": {
                "untapped_categories": ["Men's Fashion", "Electronics Accessories"],
                "geographic_expansion": ["Tamil Nadu", "Karnataka", "Andhra Pradesh"],
                "customer_segments": ["Premium buyers", "Bulk orders"]
            },
            "action_items": [
                {"priority": "High", "action": "Restock trending items", "impact": "Revenue +20%"},
                {"priority": "Medium", "action": "Improve product descriptions", "impact": "Conversion +15%"},
                {"priority": "Low", "action": "Add more product photos", "impact": "Trust +10%"}
            ]
        }
        
        return json.dumps(analytics, indent=2)


class CustomerPreferenceTool(BaseTool):
    name: str = "customer_preference"
    description: str = (
        "Retrieve and analyze customer preferences, shopping history, and behavioral patterns "
        "to provide personalized recommendations."
    )
    args_schema: Type[BaseModel] = CustomerPreferenceInput

    def _run(self, customer_id: str = None) -> str:
        """Get customer preferences and shopping patterns"""
        
        # Read from knowledge file if available
        preferences = {
            "customer_id": customer_id or "CUST001",
            "profile": {
                "name": "John Doe",  # From knowledge file
                "location": "San Francisco, California",
                "member_since": "2022",
                "tier": "Gold"
            },
            "preferences": {
                "favorite_categories": ["AI Tools", "Tech Gadgets", "Books"],
                "size_preferences": {
                    "clothing": "M",
                    "footwear": "9"
                },
                "brand_affinity": ["Tech brands", "Sustainable products"],
                "price_sensitivity": "Medium",
                "preferred_colors": ["Blue", "Black", "Gray"]
            },
            "shopping_behavior": {
                "avg_order_value": 1250,
                "purchase_frequency": "Weekly",
                "preferred_payment": "UPI",
                "delivery_preference": "Express",
                "shopping_time": "Evening (6-9 PM)"
            },
            "history_summary": {
                "total_orders": 45,
                "total_spent": 56250,
                "categories_bought": {
                    "Electronics": 40,
                    "Books": 30,
                    "Fashion": 20,
                    "Home": 10
                },
                "return_rate": 8
            },
            "personalization_signals": {
                "interests": ["AI Engineering", "Technology", "Innovation"],
                "avoid_materials": [],
                "special_requirements": ["Eco-friendly packaging preferred"]
            },
            "recommendations_config": {
                "show_premium": True,
                "show_deals": True,
                "personalized_offers": True,
                "notification_preference": "Important only"
            }
        }
        
        return json.dumps(preferences, indent=2)