<?php
// Madavi Infra Project Pvt. Ltd. – enquiry form mailer.
const TO = 'info@madaviinfra.com';
header('Content-Type: application/json');
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); echo '{"ok":false}'; exit; }
if (!empty($_POST['website'])) { echo '{"ok":true}'; exit; } // spam bot honeypot
function f($k, $max = 1000) { return trim(substr(str_replace(["\r", "\n"], ' ', strip_tags($_POST[$k] ?? '')), 0, $max)); }
$name = f('name', 100); $phone = f('phone', 30); $service = f('service', 120);
if ($name === '' || $service === '' || strlen(preg_replace('/\D/', '', $phone)) < 10) { http_response_code(400); echo '{"ok":false}'; exit; }
$email = filter_var(f('email', 120), FILTER_VALIDATE_EMAIL) ?: '';
$body = "New website enquiry (madaviinfra.com)\n\n"
 . "Name: $name\nCompany: " . f('company', 120) . "\nPhone: $phone\nEmail: $email\n"
 . "Service: $service\nSite location: " . f('site', 200) . "\nApprox. area / scope: " . f('scope', 80) . "\nNeeded by: " . f('timeline', 40) . "\nHeard via: " . f('source', 60) . "\n\nRequirement:\n" . trim(strip_tags($_POST['message'] ?? '')) . "\n\n"
 . "Page: " . f('page', 200) . "\nTime: " . date('d M Y, H:i') . "\n";
$headers = "From: Madavi Infra Website <no-reply@madaviinfra.com>\r\n" . ($email ? "Reply-To: $email\r\n" : '');
$ok = @mail(TO, "Website enquiry: $service – $name", $body, $headers);
echo json_encode(['ok' => (bool)$ok]);
