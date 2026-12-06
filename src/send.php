<?php
// Madavi Infra Project Pvt. Ltd. – enquiry form mailer with optional BOQ/drawing attachment.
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

$hasFile = isset($_FILES['boq']) && $_FILES['boq']['error'] === UPLOAD_ERR_OK && $_FILES['boq']['size'] > 0 && $_FILES['boq']['size'] <= 5 * 1024 * 1024;
$allowed = ['pdf', 'jpg', 'jpeg', 'png', 'xlsx', 'xls', 'csv'];
$ext = $hasFile ? strtolower(pathinfo($_FILES['boq']['name'], PATHINFO_EXTENSION)) : '';

if ($hasFile && in_array($ext, $allowed, true)) {
    $bnd = '==MI_' . md5(uniqid((string)mt_rand(), true));
    $headers .= "MIME-Version: 1.0\r\nContent-Type: multipart/mixed; boundary=\"$bnd\"\r\n";
    $fname = preg_replace('/[^A-Za-z0-9._-]/', '_', basename($_FILES['boq']['name']));
    $data = chunk_split(base64_encode(file_get_contents($_FILES['boq']['tmp_name'])));
    $msg = "--$bnd\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit\r\n\r\n$body\r\n"
         . "--$bnd\r\nContent-Type: application/octet-stream; name=\"$fname\"\r\nContent-Transfer-Encoding: base64\r\nContent-Disposition: attachment; filename=\"$fname\"\r\n\r\n$data\r\n--$bnd--";
    $ok = @mail(TO, "Website enquiry: $service – $name", $msg, $headers);
} else {
    $ok = @mail(TO, "Website enquiry: $service – $name", $body, $headers);
}
echo json_encode(['ok' => (bool)$ok]);
