#!/usr/bin/env python3
"""
Advanced Password Generator with Rule-Based Flow
Generates passwords using personal information with customizable length ranges
"""

import random
import string
from datetime import datetime
import sys
import os

def show_logo():
    """Display the FULLI logo"""
    print(r"""
          
███████╗██╗   ██╗██╗     ██╗     ██╗   ██╗
██╔════╝██║   ██║██║     ██║     ██║   ██║
█████╗  ██║   ██║██║     ██║     ██║   ██║
██╔══╝  ██║   ██║██║     ██║     ██║   ██║
██║      ╚██████╔╝███████╗███████╗╚██████╔╝
╚═╝       ╚═════╝ ╚══════╝╚══════╝ ╚═════╝ 
         F U L L I   W P   G E N E R A T O R
    Advanced Rule-Based Password Generator
    ======================================
""")

class AdvancedPasswordGenerator:
    def __init__(self):
        self.passwords = set()
        self.special_chars = '!@#$%&*_-+=.?'
        self.min_length = 6
        self.max_length = 35
        self.first_name = ""
        self.last_name = ""
        self.phone_digits = ""
        self.year = ""
        self.year_short = ""
        self.month = ""
        self.day = ""
        
    def get_user_input(self):
        """Get user input for personal information"""
        print("=== Advanced Rule-Based Password Generator ===")
        print("Please enter the following information:")
        print("(Leave blank if you don't want to use certain information)")
        
        first_name = input("1. First Name: ").strip()
        while not first_name:
            print("First name is required!")
            first_name = input("1. First Name: ").strip()
            
        last_name = input("2. Last Name: ").strip()
        while not last_name:
            print("Last name is required!")
            last_name = input("2. Last Name: ").strip()
            
        phone_email = input("3. Phone Number or Email (optional): ").strip()
        birth_date = input("4. Birth Date (YYYY-MM-DD, optional): ").strip()
        
        # Validate birth date format if provided
        if birth_date:
            try:
                datetime.strptime(birth_date, '%Y-%m-%d')
            except ValueError:
                print("Warning: Birth date must be in YYYY-MM-DD format! Using default.")
                birth_date = "1990-01-01"
        else:
            birth_date = "1990-01-01"
            
        return first_name, last_name, phone_email, birth_date
    
    def get_password_count(self):
        """Get the number of passwords to generate"""
        print("\n=== Password Quantity ===")
        print("How many passwords do you want to generate?")
        print("Minimum: 10,000 | Maximum: 100,000 | Recommended: 50,000")
        
        try:
            count = int(input("Enter number (10000-100000): "))
            if count < 10000:
                print("Warning: Minimum is 10,000. Setting to 10,000.")
                count = 10000
            elif count > 100000:
                print("Warning: Maximum is 100,000. Setting to 100,000.")
                count = 100000
            return count
        except ValueError:
            print("Warning: Invalid input. Using default of 50,000.")
            return 50000

    def get_password_length_range(self):
        """Get manual input for minimum and maximum password length"""
        print("\n=== Password Length Configuration ===")
        print("Enter the minimum and maximum password length")
        print("Recommended: 8-16 characters for security")
        
        try:
            min_input = input("Minimum password length (default 6): ").strip()
            min_len = int(min_input) if min_input else 6
            
            max_input = input("Maximum password length (default 35): ").strip()
            max_len = int(max_input) if max_input else 35
            
            if min_len < 1:
                print("Warning: Minimum length must be at least 1! Using 6.")
                min_len = 6
            if max_len < min_len:
                print(f"Warning: Maximum length less than minimum! Setting max to {min_len + 10}.")
                max_len = min_len + 10
            if max_len > 100:
                print("Note: Maximum length over 100 may cause performance issues.")
                
            self.min_length = min_len
            self.max_length = max_len
            
            print(f"✓ Password length range set to: {min_len} - {max_len} characters")
            
        except ValueError:
            print("Warning: Invalid input. Using default range 6-35.")
            self.min_length = 6
            self.max_length = 35

    def generate_rule_based_passwords(self, first_name, last_name, phone_email, birth_date):
        """Generate passwords using personal information in all patterns"""
        
        # Extract components from user information
        phone_digits = ''.join(filter(str.isdigit, phone_email))
        birth_parts = birth_date.split('-')
        year = birth_parts[0]
        year_short = year[2:]
        month = birth_parts[1]
        day = birth_parts[2]
        
        print("\n" + "="*60)
        print("GENERATING PASSWORDS USING YOUR INFORMATION")
        print("="*60)
        print(f"✓ Name: {first_name} {last_name}")
        print(f"✓ Birth Date: {birth_date}")
        print(f"✓ Phone/Email digits: {phone_digits[:20] if phone_digits else 'None'}")
        print(f"✓ Password length range: {self.min_length} - {self.max_length}")
        print("="*60 + "\n")
        
        # Store for later use
        self.first_name = first_name
        self.last_name = last_name
        self.phone_digits = phone_digits
        self.year = year
        self.year_short = year_short
        self.month = month
        self.day = day
        
        rules = [
            ("First Name Patterns", lambda: self.rule_first_name_patterns(first_name)),
            ("Last Name Patterns", lambda: self.rule_last_name_patterns(last_name)),
            ("First + Last Name Combinations", lambda: self.rule_first_last_combinations(first_name, last_name)),
            ("Name + Number Patterns", lambda: self.rule_name_number_combinations(first_name, last_name)),
            ("Name + Special Character Patterns", lambda: self.rule_name_special_combinations(first_name, last_name)),
            ("Phone Number Patterns", lambda: self.rule_phone_combinations(first_name, last_name, phone_digits)),
            ("Birth Date Patterns", lambda: self.rule_birth_date_combinations(first_name, last_name, year, year_short, month, day)),
            ("Mixed Personal Information", lambda: self.rule_mixed_personal_info(first_name, last_name, phone_digits, year, year_short, month, day)),
            ("Advanced Random Patterns", lambda: self.rule_advanced_personal_random(first_name, last_name, phone_digits, year, year_short, month, day)),
        ]
        
        total_generated = 0
        for rule_name, rule_func in rules:
            print(f"🔹 Rule: {rule_name}")
            start_count = len(self.passwords)
            rule_func()
            new_count = len(self.passwords)
            generated = new_count - start_count
            total_generated += generated
            print(f"   ✓ Generated: {generated:,} passwords")
            print(f"   ✓ Total so far: {new_count:,} passwords\n")
        
        print(f"✅ Total unique passwords generated: {len(self.passwords):,}")

    def rule_first_name_patterns(self, first_name):
        """Generate passwords using first name variations"""
        patterns = []
        
        name_vars = [
            first_name,
            first_name.lower(),
            first_name.upper(),
            first_name.capitalize(),
            first_name[:3],
            first_name[:2],
            first_name[0],
        ]
        
        for name in name_vars:
            # With numbers
            for num in ['', '1', '12', '123', '1234', '12345', '007', '100']:
                pattern = name + num
                if self.min_length <= len(pattern) <= self.max_length:
                    patterns.append(pattern)
            
            # With special chars
            for special in self.special_chars:
                pattern1 = name + special
                pattern2 = special + name
                if self.min_length <= len(pattern1) <= self.max_length:
                    patterns.append(pattern1)
                if self.min_length <= len(pattern2) <= self.max_length:
                    patterns.append(pattern2)
            
            # With numbers and special chars
            for num in ['1', '12', '123']:
                for special in self.special_chars[:3]:
                    pattern1 = name + num + special
                    pattern2 = special + name + num
                    if self.min_length <= len(pattern1) <= self.max_length:
                        patterns.append(pattern1)
                    if self.min_length <= len(pattern2) <= self.max_length:
                        patterns.append(pattern2)
        
        self.add_passwords(patterns)

    def rule_last_name_patterns(self, last_name):
        """Generate passwords using last name variations"""
        patterns = []
        
        name_vars = [
            last_name,
            last_name.lower(),
            last_name.upper(),
            last_name.capitalize(),
            last_name[:3],
            last_name[:2],
            last_name[0],
        ]
        
        for name in name_vars:
            for num in ['', '1', '12', '123', '1234', '12345', '007', '100']:
                pattern = name + num
                if self.min_length <= len(pattern) <= self.max_length:
                    patterns.append(pattern)
            
            for special in self.special_chars:
                pattern1 = name + special
                pattern2 = special + name
                if self.min_length <= len(pattern1) <= self.max_length:
                    patterns.append(pattern1)
                if self.min_length <= len(pattern2) <= self.max_length:
                    patterns.append(pattern2)
            
            for num in ['1', '12', '123']:
                for special in self.special_chars[:3]:
                    pattern1 = name + num + special
                    pattern2 = special + name + num
                    if self.min_length <= len(pattern1) <= self.max_length:
                        patterns.append(pattern1)
                    if self.min_length <= len(pattern2) <= self.max_length:
                        patterns.append(pattern2)
        
        self.add_passwords(patterns)

    def rule_first_last_combinations(self, first_name, last_name):
        """Generate passwords combining first and last names"""
        patterns = []
        
        name_combos = [
            first_name + last_name,
            last_name + first_name,
            first_name.capitalize() + last_name.capitalize(),
            first_name + last_name.capitalize(),
            first_name.capitalize() + last_name,
            first_name[0] + last_name,
            first_name[0].upper() + last_name.capitalize(),
            first_name + last_name[0],
            first_name.capitalize() + last_name[0].upper(),
            first_name[0].upper() + last_name[0].upper(),
            first_name[:3] + last_name,
            first_name + last_name[:3],
            first_name[:2] + last_name[:2],
        ]
        
        additional_combos = []
        for combo in name_combos:
            additional_combos.extend([
                combo,
                combo.lower(),
                combo.upper(),
                combo.capitalize(),
            ])
        
        for combo in additional_combos:
            if self.min_length <= len(combo) <= self.max_length:
                patterns.append(combo)
        
        self.add_passwords(patterns)

    def rule_name_number_combinations(self, first_name, last_name):
        """Generate passwords with names and numbers"""
        patterns = []
        
        name_bases = [
            first_name,
            last_name,
            first_name + last_name,
            first_name.capitalize() + last_name.capitalize(),
            first_name.lower() + last_name.lower(),
        ]
        
        number_patterns = [
            '1', '12', '123', '1234', '12345', '123456',
            '321', '4321', '54321', '654321',
            '11', '111', '1111', '22', '222', '2222',
            '33', '333', '3333', '00', '000', '0000',
            '007', '100', '200', '300', '999', '888', '777',
            '2020', '2021', '2022', '2023', '2024', '2025',
            '1990', '1995', '2000', '2005', '2010', '2015',
        ]
        
        for name in name_bases:
            for num in number_patterns:
                pattern1 = name + num
                pattern2 = num + name
                
                if self.min_length <= len(pattern1) <= self.max_length:
                    patterns.append(pattern1)
                if self.min_length <= len(pattern2) <= self.max_length:
                    patterns.append(pattern2)
                
                pattern3 = name.lower() + num
                pattern4 = name.upper() + num
                pattern5 = name.capitalize() + num
                
                if self.min_length <= len(pattern3) <= self.max_length:
                    patterns.append(pattern3)
                if self.min_length <= len(pattern4) <= self.max_length:
                    patterns.append(pattern4)
                if self.min_length <= len(pattern5) <= self.max_length:
                    patterns.append(pattern5)
        
        self.add_passwords(patterns)

    def rule_name_special_combinations(self, first_name, last_name):
        """Generate passwords with names and special characters"""
        patterns = []
        
        name_bases = [
            first_name,
            last_name,
            first_name + last_name,
            first_name.capitalize() + last_name.capitalize(),
            first_name.lower() + last_name.lower(),
        ]
        
        for name in name_bases:
            for special in self.special_chars:
                pattern1 = name + special
                pattern2 = special + name
                pattern3 = special + name + special
                
                if self.min_length <= len(pattern1) <= self.max_length:
                    patterns.append(pattern1)
                if self.min_length <= len(pattern2) <= self.max_length:
                    patterns.append(pattern2)
                if self.min_length <= len(pattern3) <= self.max_length:
                    patterns.append(pattern3)
                
                for special2 in self.special_chars[:5]:
                    pattern4 = name + special + special2
                    pattern5 = special + name + special2
                    pattern6 = special + special2 + name
                    
                    if self.min_length <= len(pattern4) <= self.max_length:
                        patterns.append(pattern4)
                    if self.min_length <= len(pattern5) <= self.max_length:
                        patterns.append(pattern5)
                    if self.min_length <= len(pattern6) <= self.max_length:
                        patterns.append(pattern6)
            
            for num in ['1', '12', '123']:
                for special in self.special_chars[:4]:
                    pattern7 = name + num + special
                    pattern8 = special + name + num
                    pattern9 = name + special + num
                    pattern10 = special + num + name
                    
                    patterns_to_check = [pattern7, pattern8, pattern9, pattern10]
                    for pattern in patterns_to_check:
                        if self.min_length <= len(pattern) <= self.max_length:
                            patterns.append(pattern)
        
        self.add_passwords(patterns)

    def rule_phone_combinations(self, first_name, last_name, phone_digits):
        """Generate passwords using phone number information"""
        patterns = []
        
        if phone_digits:
            phone_segments = []
            for length in [2, 3, 4, 5, 6]:
                if len(phone_digits) >= length:
                    phone_segments.append(phone_digits[:length])
                    phone_segments.append(phone_digits[-length:])
                    if len(phone_digits) > length:
                        mid = len(phone_digits) // 2
                        phone_segments.append(phone_digits[mid:mid+length])
            
            phone_segments = list(set(phone_segments))
            
            name_bases = [
                first_name,
                last_name,
                first_name + last_name,
                first_name.capitalize() + last_name.capitalize(),
                first_name.lower() + last_name.lower(),
                first_name[0] + last_name,
                first_name + last_name[0],
            ]
            
            for name in name_bases:
                for phone in phone_segments:
                    pattern1 = name + phone
                    pattern2 = phone + name
                    
                    if self.min_length <= len(pattern1) <= self.max_length:
                        patterns.append(pattern1)
                    if self.min_length <= len(pattern2) <= self.max_length:
                        patterns.append(pattern2)
                    
                    for special in self.special_chars[:3]:
                        pattern3 = name + phone + special
                        pattern4 = special + name + phone
                        
                        if self.min_length <= len(pattern3) <= self.max_length:
                            patterns.append(pattern3)
                        if self.min_length <= len(pattern4) <= self.max_length:
                            patterns.append(pattern4)
        
        self.add_passwords(patterns)

    def rule_birth_date_combinations(self, first_name, last_name, year, year_short, month, day):
        """Generate passwords using birth date information"""
        patterns = []
        
        date_combos = [
            year, year_short, month, day,
            year + month, month + year,
            year_short + month, month + year_short,
            day + month, month + day,
            year + month + day,
            year_short + month + day,
            day + month + year_short,
        ]
        
        name_bases = [
            first_name,
            last_name,
            first_name + last_name,
            first_name.capitalize() + last_name.capitalize(),
            first_name.lower() + last_name.lower(),
        ]
        
        for name in name_bases:
            for date in date_combos:
                pattern1 = name + date
                pattern2 = date + name
                
                if self.min_length <= len(pattern1) <= self.max_length:
                    patterns.append(pattern1)
                if self.min_length <= len(pattern2) <= self.max_length:
                    patterns.append(pattern2)
                
                for special in self.special_chars[:3]:
                    pattern3 = name + date + special
                    pattern4 = special + name + date
                    
                    if self.min_length <= len(pattern3) <= self.max_length:
                        patterns.append(pattern3)
                    if self.min_length <= len(pattern4) <= self.max_length:
                        patterns.append(pattern4)
        
        self.add_passwords(patterns)

    def rule_mixed_personal_info(self, first_name, last_name, phone_digits, year, year_short, month, day):
        """Generate passwords by mixing all personal information"""
        patterns = []
        
        for _ in range(3000):
            components = []
            
            name_options = [
                first_name, first_name.lower(), first_name.upper(), first_name.capitalize(),
                last_name, last_name.lower(), last_name.upper(), last_name.capitalize(),
                first_name + last_name, first_name.capitalize() + last_name.capitalize(),
                first_name[0] + last_name, first_name + last_name[0],
            ]
            components.append(random.choice(name_options))
            
            if phone_digits and random.random() > 0.3:
                phone_len = random.choice([2, 3, 4])
                if len(phone_digits) >= phone_len:
                    if random.random() > 0.5:
                        components.append(phone_digits[:phone_len])
                    else:
                        components.append(phone_digits[-phone_len:])
            
            if random.random() > 0.4:
                date_options = [year, year_short, month, day, year[-2:], month + day]
                components.append(random.choice(date_options))
            
            if random.random() > 0.2:
                num_options = ['1', '12', '123', '1234', '007', '100', '99', '88']
                components.append(random.choice(num_options))
            
            if random.random() > 0.5:
                components.append(random.choice(self.special_chars))
            
            random.shuffle(components)
            password = ''.join(str(comp) for comp in components)
            
            if self.min_length <= len(password) <= self.max_length:
                patterns.append(password)
        
        self.add_passwords(patterns)

    def rule_advanced_personal_random(self, first_name, last_name, phone_digits, year, year_short, month, day):
        """Generate advanced random passwords using personal information"""
        patterns = []
        
        personal_components = []
        
        personal_components.extend([
            first_name, first_name.lower(), first_name.upper(), first_name.capitalize(),
            last_name, last_name.lower(), last_name.upper(), last_name.capitalize(),
            first_name[:2], first_name[:3], first_name[-2:], first_name[-3:],
            last_name[:2], last_name[:3], last_name[-2:], last_name[-3:],
            first_name[0], last_name[0], first_name[0].upper(), last_name[0].upper(),
        ])
        
        if phone_digits:
            for length in [2, 3, 4, 5]:
                if len(phone_digits) >= length:
                    personal_components.extend([
                        phone_digits[:length],
                        phone_digits[-length:],
                    ])
        
        personal_components.extend([
            year, year_short, month, day,
            year[-2:], month + day, day + month,
        ])
        
        number_components = [
            '1', '2', '3', '4', '5', '6', '7', '8', '9', '0',
            '12', '23', '34', '45', '56', '67', '78', '89',
            '123', '234', '345', '456', '567', '678', '789',
            '1234', '12345', '123456',
            '00', '11', '22', '33', '44', '55', '66', '77', '88', '99',
            '000', '111', '222', '333', '444', '555', '666', '777', '888', '999',
            '007', '100', '200', '999', '888', '777',
        ]
        personal_components.extend(number_components)
        
        for _ in range(4000):
            length = random.randint(self.min_length, self.max_length)
            password = []
            
            while len(''.join(password)) < length:
                component = random.choice(personal_components + list(self.special_chars))
                password.append(str(component))
                
                if len(''.join(password)) > self.max_length + 5:
                    break
            
            final_password = ''.join(password)
            if self.min_length <= len(final_password) <= self.max_length:
                patterns.append(final_password)
        
        self.add_passwords(patterns)

    def add_passwords(self, new_passwords):
        """Add new passwords to the main collection with length validation"""
        for pwd in new_passwords:
            if self.min_length <= len(pwd) <= self.max_length:
                self.passwords.add(pwd)

    def ensure_password_count(self, target_count):
        """Ensure target password count is met using personal information"""
        current_count = len(self.passwords)
        
        if current_count < target_count:
            needed = target_count - current_count
            print(f"\n📊 Generating {needed:,} additional passwords...")
            
            additional = []
            for _ in range(needed):
                components = [
                    random.choice([self.first_name, self.last_name, 
                                 self.first_name.lower(), self.last_name.lower()]),
                    random.choice([self.year_short, self.month, self.day]),
                    random.choice(['1', '12', '123', '1234']),
                    random.choice(self.special_chars)
                ]
                random.shuffle(components)
                password = ''.join(str(comp) for comp in components)
                
                if self.min_length <= len(password) <= self.max_length:
                    additional.append(password)
            
            self.add_passwords(additional)
        
        passwords_list = list(self.passwords)
        return passwords_list[:target_count]

    def save_passwords(self, passwords, first_name, last_name):
        """Save generated passwords to a text file"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_first = ''.join(c for c in first_name if c.isalnum())
        safe_last = ''.join(c for c in last_name if c.isalnum())
        filename = f"fulli_passwords_{safe_first}_{safe_last}_{timestamp}.txt"
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("="*60 + "\n")
                f.write("FULLI PASSWORD GENERATOR - PERSONAL REPORT\n")
                f.write("="*60 + "\n\n")
                f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"For: {first_name} {last_name}\n")
                f.write(f"Total passwords generated: {len(passwords):,}\n")
                f.write(f"Password length range: {self.min_length} - {self.max_length} characters\n")
                f.write("="*60 + "\n\n")
                f.write("IMPORTANT: This file contains sensitive information!\n")
                f.write("Keep it secure and do not share with others.\n")
                f.write("="*60 + "\n\n")
                
                for i, password in enumerate(passwords, 1):
                    f.write(f"{i:8d}. {password}\n")
            
            return filename
            
        except Exception as e:
            print(f"❌ Error saving file: {e}")
            return None

    def display_statistics(self, passwords):
        """Display generation statistics"""
        print("\n" + "="*60)
        print("GENERATION COMPLETE - STATISTICS")
        print("="*60)
        print(f"✓ Total unique passwords: {len(passwords):,}")
        print(f"✓ Password length range: {self.min_length} - {self.max_length}")
        
        length_counts = {}
        for pwd in passwords:
            length = len(pwd)
            length_counts[length] = length_counts.get(length, 0) + 1
        
        print("\n📊 Password Length Distribution:")
        print("-"*40)
        for length in sorted(length_counts.keys()):
            count = length_counts[length]
            percentage = (count / len(passwords)) * 100
            bar = "█" * int(percentage / 2)
            print(f"  {length:2d} chars: {count:6,} ({percentage:5.1f}%) {bar}")
        
        print("\n🔍 Sample Generated Passwords:")
        print("-"*40)
        samples = random.sample(passwords, min(10, len(passwords)))
        for i, pwd in enumerate(samples, 1):
            print(f"  {i:2d}. {pwd} (length: {len(pwd)})")
        
        print("\n💡 Tips:")
        print("  • Use different passwords for different accounts")
        print("  • Enable two-factor authentication when available")
        print("  • Consider using a password manager")
        print("="*60)

    def run(self):
        """Execute the password generation process"""
        try:
            # Collect user information
            first_name, last_name, phone_email, birth_date = self.get_user_input()
            
            # Get password length range from user
            self.get_password_length_range()
            
            # Get target password count
            target_count = self.get_password_count()
            
            print(f"\n🚀 Starting generation of {target_count:,} passwords...")
            
            # Generate passwords using all personal information
            self.generate_rule_based_passwords(
                first_name, last_name, phone_email, birth_date
            )
            
            # Ensure target count is met
            final_passwords = self.ensure_password_count(target_count)
            
            # Save results to file
            filename = self.save_passwords(final_passwords, first_name, last_name)
            
            # Display completion information
            if filename:
                print(f"\n✅ PROCESS COMPLETE!")
                print(f"📁 Output file: {filename}")
                print(f"📂 File location: {os.path.abspath(filename)}")
                print(f"📊 File size: {os.path.getsize(filename):,} bytes")
                
                # Show final statistics
                self.display_statistics(final_passwords)
                    
            else:
                print("❌ Error: Could not create output file!")
                
        except KeyboardInterrupt:
            print("\n⚠️ Process interrupted by user")
        except Exception as e:
            print(f"\n❌ Unexpected error: {e}")
            import traceback
            traceback.print_exc()

def main():
    """Application entry point"""
    show_logo()
    
    if not sys.platform.startswith('linux'):
        print("⚠️  Note: This script works best on Linux systems")
        print("   But it should work on Windows and macOS too!\n")
    
    # Initialize and run password generator
    generator = AdvancedPasswordGenerator()
    generator.run()

if __name__ == "__main__":
    main()
