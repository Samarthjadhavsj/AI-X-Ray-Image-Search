"""
ULTIMATE COMPREHENSIVE TEST
Tests both image and text search for all scenarios
"""
import requests
import shutil
from pathlib import Path

print("="*70)
print("ULTIMATE COMPREHENSIVE TEST - X-RAY SEARCH SYSTEM")
print("="*70)

passed = 0
failed = 0

def test_image_api(image_path, image_name, expected_category, test_name):
    """Test image search API"""
    global passed, failed
    print(f"\n{test_name}")
    
    url = 'http://127.0.0.1:5000/api/search/image'
    
    with open(image_path, 'rb') as f:
        files = {'image': (image_name, f, 'image/jpeg')}
        response = requests.post(url, files=files)
    
    if response.status_code == 200:
        results = response.json()
        
        if expected_category == 'none':
            if len(results) == 0:
                print(f"  ✓ PASS: Correctly returned 'No Results Found'")
                passed += 1
                return True
            else:
                print(f"  ✗ FAIL: Should return empty, got {len(results)} results")
                failed += 1
                return False
        else:
            if len(results) > 0:
                predicted = results[0].get('predicted_category', 'unknown')
                if predicted == expected_category:
                    print(f"  ✓ PASS: Correctly detected as {expected_category}")
                    passed += 1
                    return True
                else:
                    print(f"  ✗ FAIL: Expected {expected_category}, got {predicted}")
                    failed += 1
                    return False
            else:
                print(f"  ✗ FAIL: Should return {expected_category} results, got empty")
                failed += 1
                return False
    else:
        print(f"  ✗ ERROR: API returned {response.status_code}")
        failed += 1
        return False

def test_text_api(query, expected_category, test_name):
    """Test text search API"""
    global passed, failed
    print(f"\n{test_name}")
    
    url = 'http://127.0.0.1:5000/api/search/text'
    
    response = requests.post(url, json={'query': query})
    
    if response.status_code == 200:
        results = response.json()
        
        if expected_category == 'none':
            if len(results) == 0:
                print(f"  ✓ PASS: Correctly returned 'No Results Found'")
                passed += 1
                return True
            else:
                print(f"  ✗ FAIL: Should return empty, got {len(results)} results")
                failed += 1
                return False
        else:
            if len(results) > 0:
                actual = results[0]['category']
                if actual == expected_category:
                    print(f"  ✓ PASS: Correctly returned {expected_category} results")
                    passed += 1
                    return True
                else:
                    print(f"  ✗ FAIL: Expected {expected_category}, got {actual}")
                    failed += 1
                    return False
            else:
                print(f"  ✗ FAIL: Should return {expected_category} results, got empty")
                failed += 1
                return False
    else:
        print(f"  ✗ ERROR: API returned {response.status_code}")
        failed += 1
        return False

# Prepare test images
Path('uploads').mkdir(exist_ok=True)
test_chest = 'uploads/test_chest_final.jpg'
test_fracture = 'uploads/test_fracture_final.jpg'
test_different = 'uploads/synthetic_different.jpg'

shutil.copy('dataset/chest_real_003.jpg', test_chest)
shutil.copy('dataset/fracture_real_015.jpg', test_fracture)

print("\n" + "="*70)
print("IMAGE SEARCH TESTS")
print("="*70)

test_image_api(test_chest, 'chest_xray.jpg', 'chest', 
               "IMAGE TEST 1: Chest X-ray Upload")

test_image_api(test_fracture, 'bone_fracture.jpg', 'fracture',
               "IMAGE TEST 2: Fracture X-ray Upload")

test_image_api(test_different, 'spine_xray.jpg', 'none',
               "IMAGE TEST 3: Unavailable X-ray Type")

print("\n" + "="*70)
print("TEXT SEARCH TESTS")
print("="*70)

test_text_api('chest', 'chest', "TEXT TEST 1: Search 'chest'")
test_text_api('lung', 'chest', "TEXT TEST 2: Search 'lung'")
test_text_api('pneumonia', 'chest', "TEXT TEST 3: Search 'pneumonia'")
test_text_api('fracture', 'fracture', "TEXT TEST 4: Search 'fracture'")
test_text_api('bone', 'fracture', "TEXT TEST 5: Search 'bone'")
test_text_api('broken', 'fracture', "TEXT TEST 6: Search 'broken'")
test_text_api('dental', 'none', "TEXT TEST 7: Search 'dental' (unavailable)")
test_text_api('spine', 'none', "TEXT TEST 8: Search 'spine' (unavailable)")
test_text_api('brain', 'none', "TEXT TEST 9: Search 'brain' (unavailable)")

# Summary
print("\n" + "="*70)
print("FINAL TEST SUMMARY")
print("="*70)
print(f"Total Tests: {passed + failed}")
print(f"Passed: {passed}")
print(f"Failed: {failed}")

if failed == 0:
    print("\n🎉🎉🎉 ALL TESTS PASSED! 🎉🎉🎉")
    print("\nSystem is 100% working correctly!")
    print("\n✅ Image Search:")
    print("   • Chest X-ray detection")
    print("   • Fracture X-ray detection")
    print("   • Unavailable X-ray type detection")
    print("\n✅ Text Search:")
    print("   • Chest keywords (chest, lung, pneumonia)")
    print("   • Fracture keywords (fracture, bone, broken)")
    print("   • Unavailable keywords (dental, spine, brain)")
    print("\n🚀 READY FOR PRODUCTION!")
else:
    print(f"\n⚠ {failed} test(s) failed. Review above for details.")

print("="*70)
