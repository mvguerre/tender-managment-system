#!/usr/bin/env python3
"""
Test script for the Tender Management System
This script tests the application structure without requiring database connection
"""

import sys
import os
from pathlib import Path

def test_imports():
    """Test that all modules can be imported"""
    print("🔍 Testing imports...")
    
    try:
        import fastapi
        print("✅ FastAPI imported successfully")
    except ImportError as e:
        print(f"❌ FastAPI import failed: {e}")
        return False
    
    try:
        import supabase
        print("✅ Supabase imported successfully")
    except ImportError as e:
        print(f"❌ Supabase import failed: {e}")
        return False
    
    try:
        import requests
        print("✅ Requests imported successfully")
    except ImportError as e:
        print(f"❌ Requests import failed: {e}")
        return False
    
    try:
        import pydantic
        print("✅ Pydantic imported successfully")
    except ImportError as e:
        print(f"❌ Pydantic import failed: {e}")
        return False
    
    return True

def test_models():
    """Test that models can be created"""
    print("\n🔍 Testing models...")
    
    try:
        from models import Product, Tender, Order
        print("✅ Models imported successfully")
        
        # Test creating a product
        product = Product(
            id=1,
            name="Test Product",
            sku="TEST001",
            sale_price=100.00,
            cost_price=70.00
        )
        print("✅ Product model created successfully")
        
        # Test creating a tender
        from datetime import datetime
        tender = Tender(
            id=1,
            client="Test Client",
            award_date=datetime.now(),
            description="Test tender"
        )
        print("✅ Tender model created successfully")
        
        # Test creating an order
        order = Order(
            id=1,
            tender_id=1,
            product_id=1,
            quantity=5
        )
        print("✅ Order model created successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ Models test failed: {e}")
        return False

def test_data_loader():
    """Test data loader functionality"""
    print("\n🔍 Testing data loader...")
    
    try:
        from data_loader import DataLoader
        print("✅ DataLoader imported successfully")
        
        # Test creating instance (without database connection)
        loader = DataLoader()
        print("✅ DataLoader instance created successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ DataLoader test failed: {e}")
        return False

def test_templates():
    """Test that all templates exist"""
    print("\n🔍 Testing templates...")
    
    template_files = [
        "templates/base.html",
        "templates/index.html",
        "templates/tenders.html",
        "templates/tender_detail.html",
        "templates/products.html",
        "templates/sync.html",
        "templates/error.html"
    ]
    
    all_exist = True
    for template in template_files:
        if Path(template).exists():
            print(f"✅ {template} exists")
        else:
            print(f"❌ {template} missing")
            all_exist = False
    
    return all_exist

def test_files():
    """Test that all required files exist"""
    print("\n🔍 Testing required files...")
    
    required_files = [
        "main.py",
        "models.py",
        "database.py",
        "data_loader.py",
        "requirements.txt",
        "env.example",
        "README.md",
        "database_setup.sql"
    ]
    
    all_exist = True
    for file in required_files:
        if Path(file).exists():
            print(f"✅ {file} exists")
        else:
            print(f"❌ {file} missing")
            all_exist = False
    
    return all_exist

def main():
    """Run all tests"""
    print("🚀 Testing Tender Management System")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_models,
        test_data_loader,
        test_templates,
        test_files
    ]
    
    results = []
    for test in tests:
        try:
            result = test()
            results.append(result)
        except Exception as e:
            print(f"❌ Test failed with exception: {e}")
            results.append(False)
    
    print("\n" + "=" * 50)
    print("📊 Test Results Summary")
    print("=" * 50)
    
    test_names = ["Imports", "Models", "Data Loader", "Templates", "Files"]
    for i, (name, result) in enumerate(zip(test_names, results)):
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{name:15} {status}")
    
    all_passed = all(results)
    print(f"\nOverall Status: {'✅ ALL TESTS PASSED' if all_passed else '❌ SOME TESTS FAILED'}")
    
    if all_passed:
        print("\n🎉 The Tender Management System is ready to use!")
        print("\n📋 Next steps:")
        print("1. Create a Supabase project")
        print("2. Copy env.example to .env and configure your credentials")
        print("3. Run the database_setup.sql script in Supabase")
        print("4. Run: python main.py")
        print("5. Open http://localhost:8000 in your browser")
    else:
        print("\n🔧 Please fix the failing tests before proceeding")
    
    return all_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
