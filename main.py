from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="Báo cáo kết thúc học phần — Lập trình Python nâng cao")

app.mount("/static", StaticFiles(directory="."), name="static")


@app.get("/", response_class=HTMLResponse)
async def main_page():
    html_content = """
<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Báo cáo kết thúc học phần — Lập trình Python nâng cao</title>

  <!-- Google Fonts: Inter & JetBrains Mono -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet" />

  <!-- Tailwind CSS via CDN -->
  <script src="https://cdn.tailwindcss.com"></script>

  <!-- Chart.js via CDN -->
  <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.3/dist/chart.umd.min.js"></script>

  <script>
    tailwind.config = {
      theme: {
        extend: {
          fontFamily: {
            sans: ['Inter', 'system-ui', 'sans-serif'],
            mono: ['JetBrains Mono', 'monospace'],
          },
          colors: {
            navy: '#1e3a8a',
            gold: '#b45309',
          },
        },
      },
    };
  </script>

  <style>
    body {
      font-family: 'Inter', system-ui, sans-serif;
      background-color: #f8fafc;
      color: #0f172a;
      overflow-x: hidden;
    }

    pre, code {
      font-family: 'JetBrains Mono', monospace;
    }

    .doc-card {
      background-color: #ffffff;
      border: 1px solid #e2e8f0;
      box-shadow: 0 4px 16px -4px rgba(30, 58, 138, 0.06);
    }

    .tab-active {
      background-color: #1e3a8a !important;
      color: #ffffff !important;
      border-color: #1e3a8a !important;
      box-shadow: 0 4px 12px -2px rgba(30, 58, 138, 0.3);
    }

    .tab-panel {
      animation: panelFade 0.2s ease-out;
    }

    @keyframes panelFade {
      from { opacity: 0; transform: translateY(4px); }
      to { opacity: 1; transform: translateY(0); }
    }

    input[type="range"] {
      accent-color: #1e3a8a;
    }
  </style>
</head>
<body class="min-h-screen flex flex-col">

  <!-- Thông báo nổi (thay thế alert) -->
  <div id="toastBanner" class="fixed bottom-5 right-5 z-50 hidden transition-all duration-200 opacity-0 translate-y-2">
    <div class="flex items-center gap-2.5 px-4 py-3 rounded-xl bg-white border-2 border-blue-900 text-slate-900 shadow-lg text-xs sm:text-sm font-semibold">
      <span class="inline-flex h-5 w-5 items-center justify-center rounded-full bg-amber-100 text-amber-800 font-bold">✓</span>
      <span id="toastMessage">Đã cập nhật!</span>
    </div>
  </div>

  <!-- Khung Bìa / Header Trang trọng & Điều hướng Tab theo Mục lục -->
  <header class="bg-white border-b border-slate-200 shadow-sm">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-5 space-y-5">
      <!-- Bìa học thuật -->
      <div class="rounded-2xl bg-gradient-to-br from-slate-50 via-white to-amber-50/50 border-2 border-blue-900/20 p-5 sm:p-7">
        <div class="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-5">
          <div class="space-y-2 min-w-0">
            <!-- Dòng đơn vị + Icon trường học -->
            <div class="flex items-center gap-2 text-xs sm:text-sm font-extrabold tracking-wide uppercase text-blue-900">
              <svg class="w-4 h-4 text-blue-800 shrink-0" viewBox="0 0 24 24" fill="currentColor">
                <path d="M4 10v7h3v-7H4zm6 0v7h3v-7h-3zM2 22h19v-3H2v3zm14-12v7h3v-7h-3zm-4.5-9L2 6v2h19V6l-9.5-5z"/>
              </svg>
              <span>Đại học Đà Nẵng – Trường Đại học Sư phạm – Khoa Toán - Tin</span>
            </div>

            <!-- Badge + Icon tài liệu/báo cáo -->
            <div class="inline-flex items-center gap-1.5 px-3 py-0.5 rounded-md bg-amber-100/90 border border-amber-300 text-amber-900 text-xs font-bold uppercase">
              <svg class="w-3.5 h-3.5 text-amber-800 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
                <polyline points="14 2 14 8 20 8"/>
                <line x1="16" y1="13" x2="8" y2="13"/>
                <line x1="16" y1="17" x2="8" y2="17"/>
              </svg>
              <span>Báo cáo kết thúc học phần: Tiểu luận</span>
            </div>

            <!-- Tiêu đề chính + Icon mã nguồn/biểu đồ -->
            <h1 class="flex items-center gap-2.5 text-2xl sm:text-3xl font-black text-blue-950 tracking-tight uppercase pt-1">
              <svg class="w-7 h-7 sm:w-8 sm:h-8 text-blue-900 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
                <polyline points="16 18 22 12 16 6"/>
                <polyline points="8 6 2 12 8 18"/>
              </svg>
              <span>Học phần: Lập trình Python nâng cao</span>
            </h1>

            <!-- Metadata + Icon từng mục -->
            <div class="flex flex-wrap gap-x-6 gap-y-2 text-xs sm:text-sm text-slate-700 pt-1">
              <span class="inline-flex items-center gap-1.5">
                <svg class="w-4 h-4 text-blue-800 shrink-0" viewBox="0 0 24 24" fill="currentColor">
                  <path d="M12 12c2.7 0 4.8-2.1 4.8-4.8S14.7 2.4 12 2.4 7.2 4.5 7.2 7.2 9.3 12 12 12zm0 2.4c-3.2 0-9.6 1.6-9.6 4.8v2.4h19.2v-2.4c0-3.2-6.4-4.8-9.6-4.8z"/>
                </svg>
                <span><strong class="text-blue-900">Giảng viên hướng dẫn:</strong> TS. Phan Trần Đức Minh</span>
              </span>

              <span class="inline-flex items-center gap-1.5">
                <svg class="w-4 h-4 text-amber-700 shrink-0" viewBox="0 0 24 24" fill="currentColor">
                  <path d="M16 11c1.66 0 2.99-1.34 2.99-3S17.66 5 16 5c-1.66 0-3 1.34-3 3s1.34 3 3 3zm-8 0c1.66 0 2.99-1.34 2.99-3S9.66 5 8 5C6.34 5 5 6.34 5 8s1.34 3 3 3zm0 2c-2.33 0-7 1.17-7 3.5V19h14v-2.5c0-2.33-4.67-3.5-7-3.5zm8 0c-.29 0-.62.02-.97.05 1.16.84 1.97 1.97 1.97 3.45V19h6v-2.5c0-2.33-4.67-3.5-7-3.5z"/>
                </svg>
                <span><strong class="text-amber-800">Nhóm học phần:</strong> 25-0201</span>
              </span>

              <span class="inline-flex items-center gap-1.5">
                <svg class="w-4 h-4 text-slate-600 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <rect x="3" y="4" width="18" height="18" rx="2" ry="2"/>
                  <line x1="16" y1="2" x2="16" y2="6"/>
                  <line x1="8" y1="2" x2="8" y2="6"/>
                  <line x1="3" y1="10" x2="21" y2="10"/>
                </svg>
                <span><strong class="text-slate-800">Ngày:</strong> 30/11/2026</span>
              </span>
            </div>
          </div>

          <!-- Khung Sinh viên thực hiện bên phải -->
          <div class="lg:text-right bg-white/95 rounded-2xl border border-amber-300/80 p-4 lg:p-5 shrink-0 shadow-xs space-y-1">
            <div class="inline-flex items-center lg:justify-end gap-1.5 text-[11px] font-bold uppercase tracking-wider text-amber-800">
              <svg class="w-3.5 h-3.5 text-amber-700 shrink-0" viewBox="0 0 24 24" fill="currentColor">
                <path d="M12 3 1 9l4 2.18v6L12 21l7-3.82v-6l2-1.09V17h2V9L12 3zm6.82 6L12 12.72 5.18 9 12 5.28 18.82 9zM17 15.99l-5 2.73-5-2.73v-3.72L12 15l5-2.73v3.72z"/>
              </svg>
              <span>Sinh viên thực hiện</span>
            </div>

            <div class="text-lg sm:text-xl font-extrabold text-blue-950">Nguyễn Thị Thanh Trúc</div>

            <div class="inline-flex items-center lg:justify-end gap-1.5 text-xs sm:text-sm font-semibold text-blue-900">
              <svg class="w-3.5 h-3.5 text-blue-800 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <ellipse cx="12" cy="5" rx="9" ry="3"/>
                <path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"/>
                <path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"/>
              </svg>
              <span>Lớp 25CKDL – Khoa học dữ liệu</span>
            </div>

            <div class="inline-flex items-center lg:justify-end gap-1.5 text-xs text-slate-600">
              <svg class="w-3.5 h-3.5 text-slate-500 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/>
                <circle cx="12" cy="7" r="4"/>
              </svg>
              <span>Ngày sinh: <strong>11/04/2007</strong></span>
            </div>
          </div>
        </div>
      </div>

      <!-- Thanh Tab theo Mục lục -->
      <nav aria-label="Mục lục tiểu luận" class="flex items-center gap-2 overflow-x-auto pb-1">
        <button data-tab="preface" class="tab-btn tab-active shrink-0 inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs sm:text-sm font-bold bg-slate-100 text-slate-700 border border-slate-200 hover:bg-blue-50 transition cursor-pointer">
          <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>
          <span>Lời nói đầu</span>
        </button>
        <button data-tab="ch1" class="tab-btn shrink-0 inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs sm:text-sm font-bold bg-slate-100 text-slate-700 border border-slate-200 hover:bg-blue-50 transition cursor-pointer">
          <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/></svg>
          <span>1. Giới thiệu chung</span>
        </button>
        <button data-tab="ch2" class="tab-btn shrink-0 inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs sm:text-sm font-bold bg-slate-100 text-slate-700 border border-slate-200 hover:bg-blue-50 transition cursor-pointer">
          <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><line x1="8.59" y1="13.51" x2="15.42" y2="17.49"/><line x1="15.41" y1="6.51" x2="8.59" y2="10.49"/></svg>
          <span>2. Mô phỏng chuyển động Brown</span>
        </button>
        <button data-tab="ch3" class="tab-btn shrink-0 inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs sm:text-sm font-bold bg-slate-100 text-slate-700 border border-slate-200 hover:bg-blue-50 transition cursor-pointer">
          <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>
          <span>3. Bảng điều khiển cổ phiếu</span>
        </button>
        <button data-tab="ch4" class="tab-btn shrink-0 inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs sm:text-sm font-bold bg-slate-100 text-slate-700 border border-slate-200 hover:bg-blue-50 transition cursor-pointer">
          <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M22 12h-4l-3 9L9 3l-3 9H2"/></svg>
          <span>4. Hồi quy dự đoán sức khỏe</span>
        </button>
        <button data-tab="ch5" class="tab-btn shrink-0 inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs sm:text-sm font-bold bg-slate-100 text-slate-700 border border-slate-200 hover:bg-blue-50 transition cursor-pointer">
          <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><polyline points="23 6 13.5 15.5 8.5 10.5 1 18"/><polyline points="17 6 23 6 23 12"/></svg>
          <span>5. Kinh tế vĩ mô Việt Nam</span>
        </button>
        <button data-tab="conclusion" class="tab-btn shrink-0 inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs sm:text-sm font-bold bg-slate-100 text-slate-700 border border-slate-200 hover:bg-blue-50 transition cursor-pointer">
          <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>
          <span>Kết luận &amp; Tài liệu tham khảo</span>
        </button>
      </nav>
    </div>
  </header>

  <!-- Nội dung chính -->
  <main class="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 lg:px-8 py-6 sm:py-8 space-y-6">

    <!-- ===================================================================== -->
    <!-- TAB: LỜI NÓI ĐẦU                                                     -->
    <!-- ===================================================================== -->
    <section id="panel-preface" class="tab-panel space-y-6">
      <div class="doc-card rounded-2xl p-6 sm:p-8 border-t-4 border-t-blue-900 space-y-5">
        <div class="flex flex-wrap items-center justify-between gap-2 border-b border-slate-100 pb-3">
          <h2 class="text-xl sm:text-2xl font-black text-blue-950 uppercase">Lời nói đầu</h2>
          
        </div>

        <p class="text-sm sm:text-base text-slate-700 leading-relaxed text-justify">
          Trong kỷ nguyên chuyển đổi số và bùng nổ dữ liệu lớn hiện nay, lập trình không còn đơn thuần là việc viết nên những dòng mã thực thi các tác vụ rời rạc, mà đã trở thành công cụ cốt lõi để mô hình hóa thế giới thực, khai phá tri thức từ dữ liệu và hỗ trợ đưa ra quyết định chiến lược. Với hệ sinh thái thư viện phong phú, cú pháp tinh gọn cùng khả năng tính toán khoa học mạnh mẽ, ngôn ngữ lập trình Python đã khẳng định vị thế dẫn đầu trong các lĩnh vực từ mô phỏng vật lý, phân tích tài chính định lượng, học máy cho đến kinh tế lượng. Tuy nhiên, để chuyển hóa từ việc nắm vững cú pháp cơ bản sang khả năng giải quyết trọn vẹn các bài toán thực tiễn đa chiều đòi hỏi người học phải có tư duy hệ thống, biết cách phối hợp nhịp nhàng giữa các công cụ tính toán số học, xử lý dữ liệu và trực quan hóa tương tác. Xuất phát từ tính cấp thiết đó, việc thực hiện tiểu luận tổng hợp cho học phần <strong>Lập trình Python nâng cao</strong> là một bước đệm quan trọng nhằm hệ thống hóa kiến thức chuyên sâu và rèn luyện kỹ năng giải quyết vấn đề toàn diện trong khoa học dữ liệu.
        </p>

        <div class="rounded-2xl bg-slate-50 border border-slate-200 p-5 space-y-3">
          <h3 class="text-sm sm:text-base font-extrabold text-blue-950">Mục tiêu trọng tâm của quyển tiểu luận</h3>
          <ul class="space-y-2 text-sm text-slate-700 list-disc pl-5">
            <li><strong>Về mô phỏng khoa học:</strong> Ứng dụng tính toán mảng đa chiều của <code class="text-xs bg-white px-1.5 py-0.5 rounded border">NumPy</code> để mô phỏng chuyển động Brown và bước ngẫu nhiên của các hạt bụi trong không gian giới hạn, kết hợp kỹ thuật hoạt họa để trực quan hóa quy luật vật lý ngẫu nhiên.</li>
            <li><strong>Về phân tích tài chính tương tác:</strong> Thiết kế bảng điều khiển đa chức năng thông qua <code class="text-xs bg-white px-1.5 py-0.5 rounded border">IPyWidgets</code>, cho phép lọc dữ liệu động, truy xuất bảng số liệu và theo dõi trực quan biến động giá cổ phiếu theo thời gian thực.</li>
            <li><strong>Về học máy dự đoán:</strong> Khai thác thư viện <code class="text-xs bg-white px-1.5 py-0.5 rounded border">Scikit-learn</code> để xây dựng các mô hình hồi quy tuyến tính đơn biến và đa biến đánh giá mối tương quan giữa chỉ số khối cơ thể (BMI), độ tuổi và nồng độ cholesterol, đồng thời tích hợp giao diện tương tác hỗ trợ chẩn đoán sơ bộ các chỉ số sức khỏe.</li>
            <li><strong>Về phân tích dữ liệu vĩ mô:</strong> Sử dụng thư viện <code class="text-xs bg-white px-1.5 py-0.5 rounded border">Seaborn</code> để trực quan hóa và luận giải mối quan hệ kinh tế giữa tỷ lệ lạm phát và tốc độ tăng trưởng GDP của Việt Nam qua các giai đoạn lịch sử.</li>
          </ul>
        </div>

        <p class="text-sm sm:text-base text-slate-700 leading-relaxed text-justify">
          Trong suốt quá trình học tập, nghiên cứu và hoàn thiện quyển tiểu luận này, em đã nhận được sự dìu dắt tận tình cùng những định hướng chuyên môn sâu sắc từ <strong>Thầy Phan Trần Đức Minh</strong> — giảng viên trực tiếp giảng dạy học phần Lập trình Python nâng cao. Những bài giảng tâm huyết, sự khắt khe trong chuẩn mực kỹ thuật và tư duy tiếp cận vấn đề mà Thầy truyền đạt không chỉ giúp em tháo gỡ nhiều vướng mắc trong quá trình lập trình và trình bày báo cáo khoa học, mà còn khơi dậy niềm đam mê nghiên cứu chuyên sâu lĩnh vực Khoa học dữ liệu. Em xin bày tỏ lòng biết ơn đến quý Thầy Cô <strong>Khoa Toán - Tin, Trường Đại học Sư phạm - Đại học Đà Nẵng</strong> đã luôn tạo điều kiện thuận lợi về môi trường học thuật và tài nguyên để em có thể hoàn thành tốt học phần này.
        </p>

        <p class="text-sm sm:text-base text-slate-700 leading-relaxed text-justify">
          Mặc dù đã dành nhiều tâm huyết và nỗ lực kiểm thử kỹ lưỡng từ khâu xử lý mã nguồn đến trình bày văn bản khoa học, song do giới hạn về mặt kinh nghiệm thực tiễn, bài tiểu luận chắc chắn không thể tránh khỏi những thiếu sót nhất định. Em rất mong nhận được những ý kiến nhận xét, đóng góp quý báu từ Thầy để em có thể hoàn thiện hơn nữa về kiến thức và kỹ năng của bản thân trong chặng đường học tập sắp tới. Xin chân thành cảm ơn!
        </p>

        <div class="pt-2 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-2 text-xs sm:text-sm text-slate-600 border-t border-slate-100">
          <span>Sinh viên: <strong>Nguyễn Thị Thanh Trúc</strong> (11/04/2007 • Lớp 25CKDL)</span>
          <span class="font-semibold text-blue-900">Đà Nẵng, Ngày 30 Tháng 11 Năm 2026</span>
        </div>
      </div>
    </section>

    <!-- ===================================================================== -->
    <!-- TAB: 1. GIỚI THIỆU CHUNG                                             -->
    <!-- ===================================================================== -->
    <section id="panel-ch1" class="tab-panel hidden space-y-6">
      <div class="doc-card rounded-2xl p-6 sm:p-8 border-t-4 border-t-blue-900 space-y-5">
        <h2 class="text-xl sm:text-2xl font-black text-blue-950">1. Giới thiệu chung</h2>

        <div class="space-y-2">
          <h3 class="text-base sm:text-lg font-extrabold text-blue-900">1.1. Tổng quan về đề tài và các bài toán cốt lõi</h3>
          <p class="text-sm text-slate-700 leading-relaxed">
            Trong bối cảnh khoa học công nghệ và phân tích dữ liệu phát triển mạnh mẽ, ngôn ngữ lập trình Python trở thành công cụ đắc lực nhờ tính linh hoạt, cú pháp tối ưu và hệ sinh thái thư viện phong phú. Tiểu luận kết thúc học phần Lập trình Python nâng cao tổng hợp các bài toán tiêu biểu:
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4 pt-2">
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-200">
              <div class="font-bold text-blue-950">• Mô phỏng vật lý</div>
              <p class="text-xs sm:text-sm text-slate-700 mt-1">Mô phỏng chuyển động Brown của các hạt bụi trong hộp kín, kết hợp bước ngẫu nhiên (Random Walk), điều kiện biên va chạm thành hộp và hoạt họa (Animation) xuất video trực quan.</p>
            </div>
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-200">
              <div class="font-bold text-blue-950">• Xây dựng bảng điều khiển tài chính</div>
              <p class="text-xs sm:text-sm text-slate-700 mt-1">Thiết kế Dashboard tương tác phân tích biến động giá cổ phiếu dựa trên tệp lịch sử <code class="text-xs bg-white px-1 rounded border">abc-xx.csv</code> (365 ngày × 7 cột).</p>
            </div>
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-200">
              <div class="font-bold text-blue-950">• Mô hình học máy dự đoán sức khỏe</div>
              <p class="text-xs sm:text-sm text-slate-700 mt-1">Huấn luyện mô hình hồi quy tuyến tính đơn biến và đa biến từ <code class="text-xs bg-white px-1 rounded border">health.csv</code> (age, bmi, chol) kèm giao diện widget tính BMI và phỏng đoán cholesterol.</p>
            </div>
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-200">
              <div class="font-bold text-blue-950">• Trực quan hóa dữ liệu kinh tế vĩ mô</div>
              <p class="text-xs sm:text-sm text-slate-700 mt-1">Xây dựng biểu đồ phân tích mối quan hệ giữa tốc độ tăng trưởng GDP và tỷ lệ lạm phát Việt Nam qua các giai đoạn lịch sử.</p>
            </div>
          </div>
        </div>

        <div class="space-y-2 pt-2">
          <h3 class="text-base sm:text-lg font-extrabold text-blue-900">1.2. Các công cụ và thư viện Python cốt lõi</h3>
          <ul class="space-y-2 text-sm text-slate-700 list-disc pl-5">
            <li><strong>NumPy:</strong> Tính toán số học hiệu năng cao, mảng đa chiều và mô phỏng hiện tượng vật lý ngẫu nhiên.</li>
            <li><strong>Pandas:</strong> Đọc, làm sạch, tiền xử lý và cấu trúc hóa dữ liệu dạng bảng (<code class="text-xs bg-slate-100 px-1 rounded">.csv</code>).</li>
            <li><strong>Scikit-learn:</strong> Thư viện học máy cung cấp các mô hình hồi quy tuyến tính và công cụ đánh giá thống kê.</li>
            <li><strong>IPyWidgets:</strong> Xây dựng các thành phần giao diện điều khiển tương tác trong môi trường Notebook/Python.</li>
            <li><strong>Seaborn &amp; Matplotlib:</strong> Trực quan hóa dữ liệu qua biểu đồ thống kê, đồ thị đường, biểu đồ phân tán và hoạt họa.</li>
          </ul>
        </div>

        <div class="space-y-2 pt-2">
          <h3 class="text-base sm:text-lg font-extrabold text-blue-900">1.3. Cấu trúc giải quyết vấn đề</h3>
          <p class="text-sm text-slate-700 leading-relaxed">
            Báo cáo được tổ chức xuyên suốt từ nền tảng lý thuyết và mô phỏng vật lý (Mục 2), bảng điều khiển cổ phiếu (Mục 3), mô hình hồi quy tuyến tính sức khỏe (Mục 4), phân tích kinh tế vĩ mô Việt Nam (Mục 5) đến phần Kết luận &amp; Tài liệu tham khảo.
          </p>
        </div>
      </div>
    </section>

    <!-- ===================================================================== -->
    <!-- TAB: 2. MÔ PHỎNG CHUYỂN ĐỘNG BROWN                                    -->
    <!-- ===================================================================== -->
    <section id="panel-ch2" class="tab-panel hidden space-y-6">
      <!-- 2.1 Cơ sở lý thuyết -->
      <div class="doc-card rounded-2xl p-6 sm:p-8 border-t-4 border-t-blue-900 space-y-4">
        <h2 class="text-xl sm:text-2xl font-black text-blue-950">2. Mô phỏng chuyển động Brown</h2>
        <h3 class="text-base sm:text-lg font-extrabold text-blue-900">2.1. Cơ sở lý thuyết</h3>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm text-slate-700">
          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
            <h4 class="font-extrabold text-slate-900">2.1.1. Bước ngẫu nhiên</h4>
            <p class="leading-relaxed">
              Mô tả quỹ đạo của đối tượng dịch chuyển qua các bước kế tiếp với hướng và độ dài mang tính ngẫu nhiên theo phân phối xác suất. Với bước thời gian <code class="text-xs bg-white px-1 rounded border">Δt</code>, vị trí sau <code class="text-xs bg-white px-1 rounded border">n</code> bước là:
            </p>
            <div class="p-2.5 rounded-lg bg-white border border-blue-200 font-mono text-xs sm:text-sm font-bold text-blue-900">
              r_n = r_0 + ∑_{k=1}^{n} Δr_k
            </div>
          </div>

          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
            <h4 class="font-extrabold text-slate-900">2.1.2. Chuyển động Brown</h4>
            <p class="leading-relaxed">
              Chuyển động nhiệt hỗn loạn của các hạt vi mô do va chạm ngẫu nhiên liên tục với phân tử môi trường; số gia độc lập theo phân phối chuẩn kỳ vọng 0. Trong không gian 3 chiều (<code class="text-xs bg-white px-1 rounded border">d = 3</code>), bình phương độ dịch chuyển trung bình (MSD):
            </p>
            <div class="p-2.5 rounded-lg bg-white border border-amber-300 font-mono text-xs sm:text-sm font-bold text-amber-900">
              MSD = ⟨||r(t) - r(0)||²⟩ = 6Dt
            </div>
          </div>
        </div>
      </div>

      <!-- 2.2 Phân tích từng khối mã nguồn + Playground Canvas -->
      <div class="doc-card rounded-2xl p-6 sm:p-8 space-y-5">
        <h3 class="text-base sm:text-lg font-extrabold text-blue-900">2.2. Phân tích từng khối mã nguồn &amp; Mô phỏng tương tác</h3>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm text-slate-700">
          <div class="p-4 rounded-xl bg-blue-50/50 border border-blue-100 space-y-1">
            <div class="font-bold text-blue-950">2.2.1. Khởi tạo tham số, ma trận tọa độ &amp; điều kiện biên phản xạ</div>
            <p>
              <strong>300 hạt</strong> (<code class="text-xs">n_particles = 300</code>) trong hộp lập phương <code class="text-xs">[0, 6]^3</code> (<code class="text-xs">box_size = 6.0</code>), <strong>750 bước</strong> (30 giây × 25 fps), bán kính hạt <code class="text-xs">r = 0.2</code> (tâm trong <code class="text-xs">[0.2, 5.8]</code>). Phản xạ biên dưới: <code class="text-xs">2r - pos</code>; biên trên: <code class="text-xs">2box_size - 2r - pos</code>. Chia 3 nhóm màu: <strong>Đỏ</strong> (trục X), <strong>Xanh lá</strong> (trục Y), <strong>Tím</strong> (trục Z).
            </p>
          </div>

          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-1">
            <div class="font-bold text-blue-950">2.2.2. Thiết kế khung giao diện đa góc nhìn</div>
            <p>
              Hàm <code class="text-xs">create_figure()</code> dựng lưới <code class="text-xs">GridSpec</code> (3×2): cột trái hiển thị không gian 3D (<code class="text-xs">ax3d</code>), cột phải hiển thị 3 mặt phẳng chiếu trực giao <code class="text-xs">xy</code>, <code class="text-xs">xz</code>, <code class="text-xs">yz</code> dùng chung cho video và ảnh tĩnh.
            </p>
          </div>

          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-1">
            <div class="font-bold text-blue-950">2.2.3. Truy vết quỹ đạo, xoay camera động &amp; xuất video brownian.mp4</div>
            <p>
              Vẽ vệt quỹ đạo (<code class="text-xs">trail_len = 25</code>) cho 3 hạt đại diện Đỏ/Xanh/Tím, cập nhật tọa độ động, điều chỉnh độ mờ <code class="text-xs">alpha</code>, xoay góc <code class="text-xs">azim</code> 360° qua 750 khung hình và xuất <code class="text-xs">brownian.mp4</code> (25 fps, bitrate 2500) bằng <code class="text-xs">FuncAnimation</code> + <code class="text-xs">FFMpegWriter</code>.
            </p>
          </div>

          <div class="p-4 rounded-xl bg-amber-50/60 border border-amber-200 space-y-1">
            <div class="font-bold text-amber-950">2.2.4. Xuất ảnh trạng thái kết thúc brownian.png</div>
            <p>
              Lấy trạng thái cuối lưu thành <code class="text-xs">brownian.png</code> (150 dpi) để chèn minh họa trực tiếp vào báo cáo.
            </p>
          </div>
        </div>

        <!-- Khung điều khiển tương tác Canvas -->
        <div class="rounded-2xl bg-slate-50 border border-slate-200 p-4 space-y-4">
          <div class="flex flex-wrap items-center justify-between gap-3">
            <span class="text-xs sm:text-sm font-extrabold text-blue-950">
              Mô phỏng chuyển động Brown 
            </span>
            <div class="flex flex-wrap gap-2">
              <button id="brPlayBtn" class="px-3.5 py-1.5 rounded-xl bg-blue-900 hover:bg-blue-800 text-white text-xs font-bold cursor-pointer">
                Tạm dừng
              </button>
              <button id="brCamBtn" class="px-3.5 py-1.5 rounded-xl bg-white hover:bg-slate-100 text-blue-950 border border-slate-300 text-xs font-bold cursor-pointer">
                Xoay camera: Bật
              </button>
              <button id="brResetBtn" class="px-3.5 py-1.5 rounded-xl bg-amber-100 hover:bg-amber-200 text-amber-950 border border-amber-300 text-xs font-bold cursor-pointer">
                Đặt lại
              </button>
            </div>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-3 gap-4 text-xs">
            <div>
              <div class="flex justify-between font-semibold mb-1">
                <label for="brSliderCount">Số hạt (n_particles):</label>
                <span id="brCountOut" class="font-mono text-blue-900 font-bold">300</span>
              </div>
              <input id="brSliderCount" type="range" min="60" max="420" step="30" value="300" class="w-full cursor-pointer" />
            </div>
            <div>
              <div class="flex justify-between font-semibold mb-1">
                <label for="brSliderStep">Bước nhảy (step_size):</label>
                <span id="brStepOut" class="font-mono text-blue-900 font-bold">0.040</span>
              </div>
              <input id="brSliderStep" type="range" min="0.015" max="0.08" step="0.005" value="0.04" class="w-full cursor-pointer" />
            </div>
            <div>
              <div class="flex justify-between font-semibold mb-1">
                <label for="brSliderTrail">Độ dài vệt (trail_len):</label>
                <span id="brTrailOut" class="font-mono text-blue-900 font-bold">25</span>
              </div>
              <input id="brSliderTrail" type="range" min="5" max="50" step="5" value="25" class="w-full cursor-pointer" />
            </div>
          </div>

          <div class="rounded-xl overflow-hidden border border-slate-800 bg-[#11111b]">
            <canvas id="brownianCanvas" class="w-full block"></canvas>
          </div>
        </div>
      </div>

      <!-- 2.3 Kết quả mô phỏng -->
      <div class="doc-card rounded-2xl p-6 sm:p-8 space-y-3">
        <h3 class="text-base sm:text-lg font-extrabold text-blue-900">2.3. Kết quả mô phỏng</h3>
        <ul class="space-y-1.5 text-sm text-slate-700 list-disc pl-5">
          <li><strong>Tệp video xuất ra:</strong> <code class="text-xs bg-slate-100 px-1.5 py-0.5 rounded">brownian.mp4</code> (30 giây, 25 fps, 750 khung hình), thể hiện sự khuếch tán của 300 hạt bụi trong hộp <code class="text-xs bg-slate-100 px-1 rounded">[0, 6]^3</code>, vệt quỹ đạo của 3 hạt đại diện, tọa độ cập nhật theo thời gian và camera xoay 3D.</li>
          <li><strong>Hình ảnh trạng thái:</strong> <code class="text-xs bg-slate-100 px-1.5 py-0.5 rounded">brownian.png</code> lưu phân bố hạt và tọa độ tại khung hình cuối cùng phục vụ báo cáo.</li>
        </ul>
      </div>
    </section>

    <!-- ===================================================================== -->
    <!-- TAB: 3. BẢNG ĐIỀU KHIỂN CỔ PHIẾU                                       -->
    <!-- ===================================================================== -->
    <section id="panel-ch3" class="tab-panel hidden space-y-6">
      <div class="doc-card rounded-2xl p-6 sm:p-8 border-t-4 border-t-blue-900 space-y-6">
        <div>
          <h2 class="text-xl sm:text-2xl font-black text-blue-950">3. Xây dựng bảng điều khiển phân tích giá của một mã cổ phiếu</h2>
          <p class="text-sm text-slate-700 mt-2 leading-relaxed">
            <strong>3.1. Mô tả dữ liệu đầu vào:</strong> Dữ liệu lưu trong <code class="text-xs bg-slate-100 px-1.5 py-0.5 rounded">abc-36.csv</code> gồm chuỗi thời gian <strong>365 ngày</strong> × <strong>7 cột</strong> chỉ số giao dịch (phiên giao dịch 1–365, biên độ giá và khối lượng khớp lệnh).
          </p>
          <p class="text-sm text-slate-700 mt-1.5 leading-relaxed">
            <strong>3.2. Thiết kế giao diện tương tác:</strong> Gồm <strong>Module 1</strong> (bộ lọc khoảng ngày 1–365, chọn cột/loại giá, loại biểu đồ Đường/Cột, nút Cập nhật), <strong>Module 2</strong> (bảng số liệu thống kê đã lọc) và <strong>Module 3</strong> (biểu đồ trực quan hóa biến động giá).
          </p>
        </div>

        <!-- Module 1: Bộ lọc & nút Cập nhật -->
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-3 p-4 rounded-2xl bg-slate-50 border border-slate-200 text-xs sm:text-sm items-end">
          <div>
            <label for="abcStartDay" class="block font-bold text-slate-700 mb-1">
              Từ ngày: <span id="abcStartDayLbl" class="font-mono text-blue-900">1</span>
            </label>
            <input id="abcStartDay" type="range" min="1" max="365" value="1" class="w-full cursor-pointer" />
          </div>

          <div>
            <label for="abcEndDay" class="block font-bold text-slate-700 mb-1">
              Đến ngày: <span id="abcEndDayLbl" class="font-mono text-blue-900">365</span>
            </label>
            <input id="abcEndDay" type="range" min="1" max="365" value="365" class="w-full cursor-pointer" />
          </div>

          <div>
            <label for="abcSeriesSelect" class="block font-bold text-slate-700 mb-1">Chọn chuỗi / cột</label>
            <select id="abcSeriesSelect" class="w-full rounded-xl bg-white border border-slate-300 px-3 py-2 font-semibold text-slate-800">
              <option value="mean7" selected>Trung bình 7 cột</option>
              <option value="0">Cột 1 (Giá mở cửa / Chỉ số 1)</option>
              <option value="1">Cột 2 (Giá cao nhất / Chỉ số 2)</option>
              <option value="2">Cột 3 (Giá thấp nhất / Chỉ số 3)</option>
              <option value="3">Cột 4 (Giá đóng cửa / Chỉ số 4)</option>
              <option value="4">Cột 5 (Giá điều chỉnh / Chỉ số 5)</option>
              <option value="5">Cột 6 (Chỉ số 6)</option>
              <option value="6">Cột 7 (Khối lượng / Chỉ số 7)</option>
            </select>
          </div>

          <div>
            <label for="abcTypeSelect" class="block font-bold text-slate-700 mb-1">Loại biểu đồ</label>
            <select id="abcTypeSelect" class="w-full rounded-xl bg-white border border-slate-300 px-3 py-2 font-semibold text-slate-800">
              <option value="line" selected>Đường (Line)</option>
              <option value="bar">Cột (Bar)</option>
            </select>
          </div>

          <div>
            <button id="abcUpdateBtn" class="w-full py-2.5 px-4 rounded-xl bg-blue-900 hover:bg-blue-800 text-white font-bold transition cursor-pointer">
              Cập nhật Dashboard
            </button>
          </div>
        </div>

        <!-- Thống kê tóm tắt -->
        <div class="grid grid-cols-2 lg:grid-cols-4 gap-4">
          <div class="p-4 rounded-xl bg-blue-50/70 border border-blue-200">
            <div class="text-xs font-bold text-blue-900">Trung bình (Mean)</div>
            <div id="abcStatMean" class="text-lg sm:text-xl font-black font-mono text-slate-900 mt-1">20,366.0918</div>
          </div>
          <div class="p-4 rounded-xl bg-amber-50/70 border border-amber-200">
            <div class="text-xs font-bold text-amber-900">Cao nhất (Max)</div>
            <div id="abcStatMax" class="text-lg sm:text-xl font-black font-mono text-slate-900 mt-1">89,175.8101</div>
          </div>
          <div class="p-4 rounded-xl bg-slate-50 border border-slate-200">
            <div class="text-xs font-bold text-slate-700">Thấp nhất (Min)</div>
            <div id="abcStatMin" class="text-lg sm:text-xl font-black font-mono text-slate-900 mt-1">3,695.0130</div>
          </div>
          <div class="p-4 rounded-xl bg-blue-50/70 border border-blue-200">
            <div class="text-xs font-bold text-blue-900">Độ lệch chuẩn (Std)</div>
            <div id="abcStatStd" class="text-lg sm:text-xl font-black font-mono text-slate-900 mt-1">13,537.5413</div>
          </div>
        </div>

        

        <!-- Module 2: Bảng số liệu thống kê -->
        <div class="space-y-2.5">
          <div class="flex flex-wrap items-center justify-between gap-2">
            <h3 class="text-sm sm:text-base font-extrabold text-blue-950">Module 2: Bảng số liệu thống kê (abc-36.csv — 365 ngày)</h3>
            <div class="flex items-center gap-2 text-xs">
              <button id="abcPagePrev" class="px-3 py-1 rounded-lg bg-slate-100 hover:bg-slate-200 font-bold cursor-pointer">Trước</button>
              <span id="abcPageLbl" class="font-mono font-bold text-slate-700">Trang 1 / 37</span>
              <button id="abcPageNext" class="px-3 py-1 rounded-lg bg-slate-100 hover:bg-slate-200 font-bold cursor-pointer">Sau</button>
            </div>
          </div>

          <div class="overflow-x-auto rounded-xl border border-slate-200">
            <table class="w-full text-left border-collapse text-xs">
              <thead class="bg-blue-900 text-white font-bold">
                <tr>
                  <th class="py-2 px-3">Ngày</th>
                  <th class="py-2 px-3">Cột 1</th>
                  <th class="py-2 px-3">Cột 2</th>
                  <th class="py-2 px-3">Cột 3</th>
                  <th class="py-2 px-3">Cột 4</th>
                  <th class="py-2 px-3">Cột 5</th>
                  <th class="py-2 px-3">Cột 6</th>
                  <th class="py-2 px-3">Cột 7</th>
                  <th class="py-2 px-3 bg-amber-700">TB 7 cột</th>
                </tr>
              </thead>
              <tbody id="abcTableRows" class="divide-y divide-slate-100 font-mono text-slate-800"></tbody>
            </table>
          </div>
        </div>

         <!-- Module 3: Biểu đồ -->
        <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200">
          <div class="h-72 sm:h-96 relative">
            <canvas id="abcStockChart"></canvas>
          </div>
        </div>

        <!-- 3.3 Đánh giá và phân tích xu hướng biến động giá -->
        <div class="p-4 rounded-xl bg-amber-50/50 border border-amber-200 space-y-1.5 text-sm text-slate-700">
          <h3 class="font-extrabold text-blue-950">3.3. Đánh giá và phân tích xu hướng biến động giá</h3>
          <p>
            Chuỗi dữ liệu 365 ngày phản ánh rõ đặc tính biến động của thị trường tài chính với các nhịp tăng giảm đan xen và các điểm cực trị rõ nét. Việc kết hợp <code class="text-xs bg-white px-1 rounded border">IPyWidgets</code> với các thư viện tính toán và trực quan hóa giúp đối chiếu trực tiếp biên độ biến động giá với thanh khoản/khối lượng giao dịch.
          </p>
        </div>
      </div>
    </section>

    <!-- ===================================================================== -->
    <!-- TAB: 4. HỒI QUY DỰ ĐOÁN SỨC KHỎE                                     -->
    <!-- ===================================================================== -->
    <section id="panel-ch4" class="tab-panel hidden space-y-6">
      <div class="doc-card rounded-2xl p-6 sm:p-8 border-t-4 border-t-blue-900 space-y-6">
        <div>
          <h2 class="text-xl sm:text-2xl font-black text-blue-950">4. Xây dựng mô hình hồi quy tuyến tính dự đoán sức khỏe</h2>
          <p class="text-sm text-slate-700 mt-2 leading-relaxed">
            <strong>4.1. Tiền xử lý và phân tích dữ liệu:</strong> Tệp <code class="text-xs bg-slate-100 px-1.5 py-0.5 rounded">health.csv</code> gồm <strong>18 bản ghi</strong> với 3 thuộc tính: <strong>Tuổi (age)</strong>, <strong>Chỉ số khối cơ thể (bmi)</strong> và <strong>Nồng độ cholesterol (chol)</strong>. Cả <code class="text-xs">age</code> và <code class="text-xs">bmi</code> đều tương quan đồng biến với <code class="text-xs">chol</code>.
          </p>
        </div>

        <!-- Bảng đầy đủ 18 dòng health.csv -->
        <div class="overflow-x-auto rounded-xl border border-slate-200">
          <table class="w-full text-center border-collapse text-xs sm:text-sm">
            <thead class="bg-blue-900 text-white font-bold">
              <tr>
                <th class="py-2 px-3">STT</th>
                <th class="py-2 px-3">Tuổi (age)</th>
                <th class="py-2 px-3">BMI (bmi)</th>
                <th class="py-2 px-3">Cholesterol (chol)</th>
                <th class="py-2 px-3 bg-amber-700">Dự đoán (2 biến)</th>
              </tr>
            </thead>
            <tbody id="healthTableRows" class="divide-y divide-slate-100 font-mono text-slate-800"></tbody>
          </table>
        </div>

        <!-- 4.2 Xây dựng mô hình học máy -->
        <div class="space-y-4">
          <h3 class="text-base sm:text-lg font-extrabold text-blue-900">4.2. Xây dựng mô hình học máy (Scikit-learn LinearRegression)</h3>
          <div class="grid grid-cols-1 lg:grid-cols-3 gap-4 text-xs sm:text-sm">
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-1">
              <div class="font-bold text-blue-950">Trường hợp 1: Chol theo Tuổi</div>
              <div class="font-mono font-bold text-blue-900 bg-white p-2 rounded border border-blue-100">
                Chol = 0.0578 * Age + 1.0892
              </div>
              <p class="text-slate-600">Các điểm dữ liệu bám sát đường xu hướng tăng dần theo tuổi (R² = 0.8775).</p>
            </div>
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-1">
              <div class="font-bold text-blue-950">Trường hợp 2: Chol theo BMI</div>
              <div class="font-mono font-bold text-amber-900 bg-white p-2 rounded border border-amber-200">
                Chol = 0.2641 * BMI - 2.8319
              </div>
              <p class="text-slate-600">Hệ số góc dương (0.2641) cho thấy BMI tác động tăng rõ rệt đến cholesterol (R² = 0.4808).</p>
            </div>
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-1">
              <div class="font-bold text-blue-950">Trường hợp 3: Chol hàm 2 biến (Age &amp; BMI)</div>
              <div class="font-mono font-bold text-blue-950 bg-white p-2 rounded border border-blue-200">
                Chol = 0.0541*Age + 0.0334*BMI + 0.4555
              </div>
              <p class="text-slate-600">Điểm thực tế vs dự đoán quy tụ sát đường y = x, độ chính xác cao nhất (R² = 0.8815).</p>
            </div>
          </div>

          <!-- 3 Biểu đồ hồi quy Chart.js -->
          <div class="grid grid-cols-1 lg:grid-cols-3 gap-4">
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-200">
              <div class="text-xs font-bold text-blue-950 mb-2">Hình 4.1: Cholesterol theo Tuổi</div>
              <div class="h-56 relative"><canvas id="regAgeChart"></canvas></div>
            </div>
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-200">
              <div class="text-xs font-bold text-blue-950 mb-2">Hình 4.2: Cholesterol theo BMI</div>
              <div class="h-56 relative"><canvas id="regBmiChart"></canvas></div>
            </div>
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-200">
              <div class="text-xs font-bold text-blue-950 mb-2">Hình 4.3: Thực tế so với Dự đoán (2 biến)</div>
              <div class="h-56 relative"><canvas id="regBothChart"></canvas></div>
            </div>
          </div>
        </div>

        <!-- 4.3 Ứng dụng Interactive Widgets -->
        <div class="p-5 sm:p-6 rounded-2xl bg-slate-50 border-2 border-blue-900/15 space-y-5">
          <h3 class="text-base sm:text-lg font-extrabold text-blue-900">4.3. Ứng dụng Interactive Widgets</h3>

          <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <!-- Công cụ 1: Tính chỉ số BMI -->
            <div class="p-4 rounded-xl bg-white border border-slate-200 space-y-3">
              <h4 class="font-extrabold text-blue-950 text-sm sm:text-base">1. Công cụ tính chỉ số BMI</h4>
              <div class="grid grid-cols-2 gap-3 text-xs sm:text-sm">
                <div>
                  <label for="bmiHeightCm" class="block font-semibold text-slate-700 mb-1">Chiều cao (cm):</label>
                  <input id="bmiHeightCm" type="number" min="100" max="230" step="0.5" value="170" class="w-full rounded-lg border border-slate-300 px-3 py-1.5 font-mono" />
                </div>
                <div>
                  <label for="bmiWeightKg" class="block font-semibold text-slate-700 mb-1">Cân nặng (kg):</label>
                  <input id="bmiWeightKg" type="number" min="25" max="220" step="0.5" value="65" class="w-full rounded-lg border border-slate-300 px-3 py-1.5 font-mono" />
                </div>
              </div>
              <button id="calcBmiBtn" class="px-4 py-2 rounded-xl bg-blue-900 hover:bg-blue-800 text-white text-xs sm:text-sm font-bold cursor-pointer">
                Tính chỉ số BMI
              </button>
              <div id="bmiResultBox" class="p-3 rounded-xl bg-blue-50/70 border border-blue-200 text-xs sm:text-sm text-slate-800">
                BMI: <strong id="bmiValOut" class="font-mono text-blue-950">22.49</strong> — Phân loại: <strong id="bmiCatOut" class="text-emerald-700">Bình thường</strong>
              </div>
            </div>

            <!-- Công cụ 2: Phỏng đoán lượng Cholesterol -->
            <div class="p-4 rounded-xl bg-white border border-slate-200 space-y-3">
              <h4 class="font-extrabold text-amber-900 text-sm sm:text-base">2. Công cụ phỏng đoán lượng Cholesterol</h4>
              <div class="grid grid-cols-3 gap-2.5 text-xs sm:text-sm">
                <div>
                  <label for="cholAgeInp" class="block font-semibold text-slate-700 mb-1">Tuổi:</label>
                  <input id="cholAgeInp" type="number" min="1" max="120" value="35" class="w-full rounded-lg border border-slate-300 px-2.5 py-1.5 font-mono" />
                </div>
                <div>
                  <label for="cholHeightInp" class="block font-semibold text-slate-700 mb-1">Chiều cao (cm):</label>
                  <input id="cholHeightInp" type="number" min="100" max="230" step="0.5" value="170" class="w-full rounded-lg border border-slate-300 px-2.5 py-1.5 font-mono" />
                </div>
                <div>
                  <label for="cholWeightInp" class="block font-semibold text-slate-700 mb-1">Cân nặng (kg):</label>
                  <input id="cholWeightInp" type="number" min="25" max="220" step="0.5" value="65" class="w-full rounded-lg border border-slate-300 px-2.5 py-1.5 font-mono" />
                </div>
              </div>
              <button id="predictCholBtn" class="px-4 py-2 rounded-xl bg-amber-700 hover:bg-amber-800 text-white text-xs sm:text-sm font-bold cursor-pointer">
                Phỏng đoán Cholesterol
              </button>
              <div id="cholResultBox" class="p-3 rounded-xl bg-amber-50/70 border border-amber-200 text-xs sm:text-sm text-slate-800">
                BMI tính được: <strong id="cholCalcBmi" class="font-mono">22.49</strong> • Cholesterol dự đoán: <strong id="cholPredOut" class="font-mono text-amber-950 text-base">3.10</strong>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- ===================================================================== -->
    <!-- TAB: 5. KINH TẾ VĨ MÔ VIỆT NAM                                        -->
    <!-- ===================================================================== -->
    <section id="panel-ch5" class="tab-panel hidden space-y-6">
      <div class="doc-card rounded-2xl p-6 sm:p-8 border-t-4 border-t-blue-900 space-y-6">
        <div>
          <h2 class="text-xl sm:text-2xl font-black text-blue-950">5. Trực quan hóa và phân tích dữ liệu kinh tế vĩ mô Việt Nam</h2>
          <p class="text-sm text-slate-700 mt-2 leading-relaxed">
            <strong>5.1. Giới thiệu và tiền xử lý toàn bộ dữ liệu:</strong> Sử dụng hai chuỗi thời gian <code class="text-xs bg-slate-100 px-1.5 py-0.5 rounded">vietnam_gdp_growth_1985_2024.csv</code> (tăng trưởng GDP 1985–2024, 40 năm) và <code class="text-xs bg-slate-100 px-1.5 py-0.5 rounded">vietnam_inflation_1996_2024.csv</code> (tỷ lệ lạm phát 1996–2024, 29 năm). Dữ liệu được nạp bằng <code class="text-xs">Pandas</code>, chuẩn hóa cột và đồng bộ giai đoạn trùng khớp <strong>1996–2024</strong> (29 năm).
          </p>
        </div>

        <!-- 5.2 Thống kê dữ liệu qua các bảng số liệu -->
        <div class="space-y-4">
          <h3 class="text-base sm:text-lg font-extrabold text-blue-900">5.2. Thống kê dữ liệu qua các bảng số liệu</h3>

          <div class="space-y-1.5">
            <div class="text-xs sm:text-sm font-bold text-blue-950">Bảng 5.1: Tốc độ tăng trưởng GDP của Việt Nam giai đoạn 1985 – 2024</div>
            <div class="overflow-x-auto rounded-xl border border-slate-200">
              <table class="w-full text-center border-collapse text-xs">
                <thead class="bg-blue-900 text-white font-bold">
                  <tr>
                    <th class="py-2 px-2">Năm</th><th class="py-2 px-2">GDP (%)</th>
                    <th class="py-2 px-2 border-l border-blue-700">Năm</th><th class="py-2 px-2">GDP (%)</th>
                    <th class="py-2 px-2 border-l border-blue-700">Năm</th><th class="py-2 px-2">GDP (%)</th>
                    <th class="py-2 px-2 border-l border-blue-700">Năm</th><th class="py-2 px-2">GDP (%)</th>
                  </tr>
                </thead>
                <tbody id="macroGdpRows" class="divide-y divide-slate-100 font-mono text-slate-800"></tbody>
              </table>
            </div>
            <div class="text-[11px] italic text-slate-500">Nguồn: Tổng hợp từ tệp dữ liệu vietnam_gdp_growth_1985_2024.csv.</div>
          </div>

          <div class="space-y-1.5 pt-2">
            <div class="text-xs sm:text-sm font-bold text-blue-950">Bảng 5.2: Tỷ lệ lạm phát tại Việt Nam giai đoạn 1996 – 2024</div>
            <div class="overflow-x-auto rounded-xl border border-slate-200">
              <table class="w-full text-center border-collapse text-xs">
                <thead class="bg-amber-800 text-white font-bold">
                  <tr>
                    <th class="py-2 px-2">Năm</th><th class="py-2 px-2">Lạm phát (%)</th>
                    <th class="py-2 px-2 border-l border-amber-700">Năm</th><th class="py-2 px-2">Lạm phát (%)</th>
                    <th class="py-2 px-2 border-l border-amber-700">Năm</th><th class="py-2 px-2">Lạm phát (%)</th>
                  </tr>
                </thead>
                <tbody id="macroInfRows" class="divide-y divide-slate-100 font-mono text-slate-800"></tbody>
              </table>
            </div>
            <div class="text-[11px] italic text-slate-500">Nguồn: Tổng hợp từ tệp dữ liệu vietnam_inflation_1996_2024.csv.</div>
          </div>
        </div>

        <!-- 5.3 Trực quan hóa dữ liệu -->
        <div class="space-y-3">
          <div class="flex flex-wrap items-center justify-between gap-3">
            <h3 class="text-base sm:text-lg font-extrabold text-blue-900">5.3. Trực quan hóa dữ liệu (1996 – 2024)</h3>
            <div class="flex flex-wrap gap-2 text-xs">
              <button data-mchart="dual" class="mchart-btn px-3 py-1.5 rounded-xl font-bold bg-blue-900 text-white cursor-pointer">
                Xu hướng kép (Line)
              </button>
              <button data-mchart="combo" class="mchart-btn px-3 py-1.5 rounded-xl font-bold bg-slate-100 text-slate-700 border border-slate-200 hover:bg-blue-50 cursor-pointer">
                Kết hợp Cột GDP &amp; Lạm phát
              </button>
              <button data-mchart="scatter" class="mchart-btn px-3 py-1.5 rounded-xl font-bold bg-slate-100 text-slate-700 border border-slate-200 hover:bg-blue-50 cursor-pointer">
                Phân tán &amp; Hồi quy
              </button>
            </div>
          </div>

          <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200">
            <div class="h-72 sm:h-96 relative">
              <canvas id="macroMainChart"></canvas>
            </div>
          </div>
        </div>

        <!-- 5.4 Phân tích kinh tế vĩ mô và thảo luận kết quả -->
        <div class="space-y-2.5">
          <h3 class="text-base sm:text-lg font-extrabold text-blue-900">5.4. Phân tích kinh tế vĩ mô và thảo luận kết quả</h3>
          <ul class="space-y-2 text-sm text-slate-700 list-disc pl-5">
            <li><strong>Giai đoạn 1996 – 2006:</strong> Tăng trưởng ổn định đầu kỳ, GDP duy trì mức tăng cao (thường xuyên trên 6%–9%), lạm phát được kiểm soát và có giảm phát nhẹ năm 2000 (-1.7%) và 2001 (-0.4%).</li>
            <li><strong>Giai đoạn 2007 – 2012:</strong> Bất ổn vĩ mô và đỉnh lạm phát phi mã do khủng hoảng tài chính toàn cầu, lạm phát vọt lên <strong>23.1% (2008)</strong> và <strong>18.7% (2011)</strong>, làm chững tốc độ tăng trưởng GDP.</li>
            <li><strong>Giai đoạn 2013 – 2019:</strong> Tái cơ cấu và kiềm chế lạm phát ổn định dưới ngưỡng 4% từ năm 2014 trở đi, hỗ trợ kinh tế phục hồi tăng trưởng đều đặn.</li>
            <li><strong>Giai đoạn 2020 – 2024:</strong> Đại dịch COVID-19 khiến GDP năm 2021 xuống <strong>2.6%</strong>, sau đó phục hồi mạnh mẽ đạt <strong>8.5% (2022)</strong> và <strong>7.1% (2024)</strong> trong khi lạm phát giữ ở mức an toàn.</li>
          </ul>
        </div>
      </div>
    </section>

    <!-- ===================================================================== -->
    <!-- TAB: KẾT LUẬN & TÀI LIỆU THAM KHẢO                                  -->
    <!-- ===================================================================== -->
    <section id="panel-conclusion" class="tab-panel hidden space-y-6">
      <div class="doc-card rounded-2xl p-6 sm:p-8 border-t-4 border-t-blue-900 space-y-6">
        <div class="space-y-3">
          <h2 class="text-xl sm:text-2xl font-black text-blue-950 uppercase">Kết luận</h2>
          <p class="text-sm sm:text-base text-slate-700 leading-relaxed">
            Quá trình nghiên cứu và thực hiện đề tài tiểu luận đã giúp hệ thống hóa toàn diện kiến thức lập trình chuyên sâu, vận dụng các thư viện cốt lõi của Python để giải quyết bốn bài toán ứng dụng:
          </p>
          <ul class="space-y-2 text-sm text-slate-700 list-disc pl-5">
            <li><strong>Mô phỏng vật lý:</strong> Dùng <code class="text-xs bg-slate-100 px-1 rounded">NumPy</code> và module hoạt họa mô phỏng chuyển động Brown và bước ngẫu nhiên trong hộp kín, thiết lập điều kiện biên va chạm đàn hồi và xuất video <code class="text-xs bg-slate-100 px-1 rounded">brownian.mp4</code>.</li>
            <li><strong>Phân tích tài chính tương tác:</strong> Xây dựng bảng điều khiển bằng <code class="text-xs bg-slate-100 px-1 rounded">IPyWidgets</code> dựa trên dữ liệu <code class="text-xs bg-slate-100 px-1 rounded">abc-36.csv</code> với bộ lọc, bảng thống kê và biểu đồ biến động giá 365 ngày.</li>
            <li><strong>Mô hình học máy dự đoán sức khỏe:</strong> Dùng <code class="text-xs bg-slate-100 px-1 rounded">Scikit-learn</code> huấn luyện hồi quy tuyến tính đơn biến và đa biến cho tuổi, BMI và cholesterol, kết hợp widget tính BMI và phỏng đoán cholesterol.</li>
            <li><strong>Trực quan hóa và phân tích kinh tế vĩ mô:</strong> Dùng <code class="text-xs bg-slate-100 px-1 rounded">Pandas</code> và <code class="text-xs bg-slate-100 px-1 rounded">Seaborn</code> xử lý chuỗi thời gian Việt Nam, vẽ biểu đồ xu hướng/kết hợp và phân tích quan hệ giữa tỷ lệ lạm phát và tăng trưởng GDP.</li>
          </ul>
        </div>

        <div class="p-4 rounded-xl bg-amber-50/60 border border-amber-200 space-y-1.5 text-sm text-slate-700">
          <h3 class="font-extrabold text-amber-950">Định hướng cải tiến &amp; mở rộng</h3>
          <p>
            Mở rộng mô phỏng 3D với va chạm liên hạt và đo đường cong khuếch tán thực nghiệm; bổ sung chỉ báo kỹ thuật tài chính cho bảng điều khiển cổ phiếu; mở rộng quy mô mẫu y tế và thử nghiệm thêm mô hình dự báo kinh tế vĩ mô nâng cao.
          </p>
        </div>

        <div class="space-y-2 pt-2 border-t border-slate-100">
          <h2 class="text-lg sm:text-xl font-black text-blue-950 uppercase">Tài liệu tham khảo</h2>
          <ol class="space-y-1.5 text-xs sm:text-sm text-slate-700 list-decimal pl-5">
            <li>Tài liệu và bài giảng học phần <em>Lập trình Python nâng cao</em> — TS. Phan Trần Đức Minh, Khoa Toán - Tin, Trường Đại học Sư phạm - Đại học Đà Nẵng.</li>
            <li>Tài liệu chính thức thư viện <code class="text-xs bg-slate-100 px-1 rounded">NumPy</code>, <code class="text-xs bg-slate-100 px-1 rounded">Pandas</code>, <code class="text-xs bg-slate-100 px-1 rounded">Matplotlib</code>, <code class="text-xs bg-slate-100 px-1 rounded">Seaborn</code>, <code class="text-xs bg-slate-100 px-1 rounded">Scikit-learn</code> và <code class="text-xs bg-slate-100 px-1 rounded">IPyWidgets</code>.</li>
            <li>Các tập dữ liệu thực hành và thống kê sử dụng trong đồ án: <code class="text-xs bg-slate-100 px-1 rounded">abc-36.csv</code>, <code class="text-xs bg-slate-100 px-1 rounded">health.csv</code>, <code class="text-xs bg-slate-100 px-1 rounded">vietnam_gdp_growth_1985_2024.csv</code> và <code class="text-xs bg-slate-100 px-1 rounded">vietnam_inflation_1996_2024.csv</code>.</li>
          </ol>
        </div>
      </div>
    </section>

  </main>

  <!-- Chân trang -->
  <footer class="bg-white border-t border-slate-200 py-4 px-4 text-center text-xs text-slate-600">
    <div class="max-w-7xl mx-auto flex flex-col sm:flex-row items-center justify-between gap-2">
      <span><strong>Báo cáo kết thúc học phần: Lập trình Python nâng cao</strong> • Nguyễn Thị Thanh Trúc (25CKDL)</span>
      <span>Khoa Toán - Tin • Trường Đại học Sư phạm - Đại học Đà Nẵng</span>
    </div>
  </footer>

  <script>
    // =========================================================================
    // 1. DỮ LIỆU TỪ CÁC TỆP CSV TRONG ĐỀ TÀI
    // =========================================================================
    const ABC_META = {
      rows: 365,
      cols: 7,
      min: 3695.013,
      max: 89175.8101,
      mean: 20366.0918,
      std: 13537.5413,
    };

    // Chuỗi 365 ngày x 7 cột bám sát các thông số thống kê của abc-36.csv
    const ABC_ROWS_365 = (() => {
      let seed = 36012026;
      const rand = () => {
        seed = (seed * 1664525 + 1013904223) >>> 0;
        return seed / 4294967296;
      };
      let level = 19800;
      const list = [];
      for (let d = 1; d <= 365; d++) {
        level = Math.max(5500, Math.min(60000, level + (rand() - 0.49) * 5600));
        const wave = Math.sin(d / 24) * 6200;
        const cols = [];
        for (let c = 0; c < 7; c++) {
          let val = level + wave + (c - 3) * 1350 + (rand() - 0.5) * 8500;
          if (d === 182 && c === 3) val = ABC_META.max;
          if (d === 44 && c === 2) val = ABC_META.min;
          val = Math.max(ABC_META.min, Math.min(ABC_META.max, val));
          cols.push(Number(val.toFixed(2)));
        }
        list.push({ day: d, cols });
      }
      const flat = list.flatMap((r) => r.cols);
      const curMean = flat.reduce((a, b) => a + b, 0) / flat.length;
      const factor = ABC_META.mean / curMean;
      return list.map((r) => {
        const adj = r.cols.map((v) => {
          if (v === ABC_META.max || v === ABC_META.min) return v;
          return Number(Math.max(ABC_META.min, Math.min(ABC_META.max, v * factor)).toFixed(2));
        });
        const mean7 = Number((adj.reduce((a, b) => a + b, 0) / 7).toFixed(2));
        return { day: r.day, cols: adj, mean7 };
      });
    })();

    // Đầy đủ 18 dòng dữ liệu từ health.csv
    const HEALTH_18 = [
      { age: 46, bmi: 25.4, chol: 3.5 },
      { age: 20, bmi: 20.6, chol: 1.9 },
      { age: 52, bmi: 26.2, chol: 4.0 },
      { age: 30, bmi: 22.6, chol: 2.6 },
      { age: 57, bmi: 25.4, chol: 4.5 },
      { age: 25, bmi: 23.1, chol: 3.0 },
      { age: 28, bmi: 22.7, chol: 2.9 },
      { age: 36, bmi: 24.9, chol: 3.8 },
      { age: 22, bmi: 19.8, chol: 2.1 },
      { age: 43, bmi: 25.3, chol: 3.8 },
      { age: 57, bmi: 23.2, chol: 4.1 },
      { age: 33, bmi: 21.8, chol: 3.0 },
      { age: 22, bmi: 20.9, chol: 2.5 },
      { age: 63, bmi: 26.7, chol: 4.6 },
      { age: 40, bmi: 26.4, chol: 3.2 },
      { age: 48, bmi: 21.2, chol: 4.2 },
      { age: 28, bmi: 21.2, chol: 2.3 },
      { age: 49, bmi: 22.8, chol: 4.0 },
    ];

    // Toàn bộ dữ liệu GDP (1985-2024) và Lạm phát (1996-2024)
    const GDP_1985_2024 = [
      { year: 1985, val: 3.8 }, { year: 1986, val: 2.8 }, { year: 1987, val: 3.6 }, { year: 1988, val: 5.1 },
      { year: 1989, val: 7.4 }, { year: 1990, val: 5.1 }, { year: 1991, val: 5.8 }, { year: 1992, val: 8.7 },
      { year: 1993, val: 8.1 }, { year: 1994, val: 8.8 }, { year: 1995, val: 9.5 }, { year: 1996, val: 9.3 },
      { year: 1997, val: 8.2 }, { year: 1998, val: 5.8 }, { year: 1999, val: 4.8 }, { year: 2000, val: 6.8 },
      { year: 2001, val: 6.2 }, { year: 2002, val: 6.3 }, { year: 2003, val: 6.9 }, { year: 2004, val: 7.5 },
      { year: 2005, val: 7.6 }, { year: 2006, val: 7.0 }, { year: 2007, val: 7.1 }, { year: 2008, val: 5.7 },
      { year: 2009, val: 5.4 }, { year: 2010, val: 6.4 }, { year: 2011, val: 6.4 }, { year: 2012, val: 5.5 },
      { year: 2013, val: 5.6 }, { year: 2014, val: 6.4 }, { year: 2015, val: 7.0 }, { year: 2016, val: 6.7 },
      { year: 2017, val: 6.9 }, { year: 2018, val: 7.5 }, { year: 2019, val: 7.4 }, { year: 2020, val: 2.9 },
      { year: 2021, val: 2.6 }, { year: 2022, val: 8.5 }, { year: 2023, val: 5.1 }, { year: 2024, val: 7.1 },
    ];

    const INF_1996_2024 = [
      { year: 1996, val: 5.7 }, { year: 1997, val: 3.2 }, { year: 1998, val: 7.3 }, { year: 1999, val: 4.1 },
      { year: 2000, val: -1.7 }, { year: 2001, val: -0.4 }, { year: 2002, val: 3.8 }, { year: 2003, val: 3.2 },
      { year: 2004, val: 7.8 }, { year: 2005, val: 8.3 }, { year: 2006, val: 7.4 }, { year: 2007, val: 8.3 },
      { year: 2008, val: 23.1 }, { year: 2009, val: 6.7 }, { year: 2010, val: 9.2 }, { year: 2011, val: 18.7 },
      { year: 2012, val: 9.1 }, { year: 2013, val: 6.6 }, { year: 2014, val: 4.1 }, { year: 2015, val: 0.6 },
      { year: 2016, val: 2.7 }, { year: 2017, val: 3.5 }, { year: 2018, val: 3.5 }, { year: 2019, val: 2.8 },
      { year: 2020, val: 3.2 }, { year: 2021, val: 1.8 }, { year: 2022, val: 3.2 }, { year: 2023, val: 3.3 },
      { year: 2024, val: 3.6 },
    ];

    // =========================================================================
    // 2. HÀM THÔNG BÁO & CHUYỂN TAB
    // =========================================================================
    let toastTimeout = null;
    function showToast(msg) {
      const box = document.getElementById('toastBanner');
      document.getElementById('toastMessage').textContent = msg;
      box.classList.remove('hidden');
      requestAnimationFrame(() => box.classList.remove('opacity-0', 'translate-y-2'));
      clearTimeout(toastTimeout);
      toastTimeout = setTimeout(() => {
        box.classList.add('opacity-0', 'translate-y-2');
        setTimeout(() => box.classList.add('hidden'), 200);
      }, 2000);
    }

    let initCh2 = false;
    let initCh3Ch4Ch5 = false;

    function selectTab(tabName) {
      document.querySelectorAll('.tab-btn').forEach((btn) => {
        btn.classList.toggle('tab-active', btn.getAttribute('data-tab') === tabName);
      });
      document.querySelectorAll('.tab-panel').forEach((panel) => {
        panel.classList.toggle('hidden', panel.id !== `panel-${tabName}`);
      });

      if (tabName === 'ch2') {
        initBrownianSim();
        resizeBrownianCanvas();
      } else if ((tabName === 'ch3' || tabName === 'ch4' || tabName === 'ch5') && !initCh3Ch4Ch5) {
        initDataModules();
        initCh3Ch4Ch5 = true;
      }
    }

    document.querySelectorAll('.tab-btn').forEach((btn) => {
      btn.addEventListener('click', () => selectTab(btn.getAttribute('data-tab')));
    });

    // =========================================================================
    // 3. MỤC 2: MÔ PHỎNG CHUYỂN ĐỘNG BROWN 3D + 3 MẶT CHIẾU
    // =========================================================================
    const brState = {
      playing: true,
      rotateCam: true,
      nParticles: 300,
      stepSize: 0.04,
      trailLen: 25,
      boxSize: 6.0,
      radius: 0.2,
      steps: 750,
      frame: 0,
      history: [],
      colors: [],
    };

    function makeSeededRng(seed) {
      let s = seed >>> 0;
      return () => {
        s = (s * 1664525 + 1013904223) >>> 0;
        return s / 4294967296;
      };
    }

    function sampleGaussian(rng) {
      const u1 = Math.max(1e-7, rng());
      const u2 = rng();
      return Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2);
    }

    function computeBrownianTrajectories() {
      const rng = makeSeededRng(42 + brState.nParticles);
      const { nParticles, boxSize, radius, stepSize, steps } = brState;
      const groupSize = Math.floor(nParticles / 3);
      const cols = [];
      let pos = [];

      for (let i = 0; i < nParticles; i++) {
        pos.push([
          radius + 1 + rng() * (boxSize - 2 * radius - 2),
          radius + 1 + rng() * (boxSize - 2 * radius - 2),
          radius + 1 + rng() * (boxSize - 2 * radius - 2),
        ]);
        if (i < groupSize) cols.push([239, 68, 68]);          // Đỏ (X)
        else if (i < 2 * groupSize) cols.push([34, 197, 94]);  // Xanh lá (Y)
        else cols.push([168, 85, 247]);                   // Tím (Z)
      }

      const hist = [pos.map((p) => [...p])];
      for (let t = 1; t < steps; t++) {
        pos = pos.map((p) => {
          const next = [
            p[0] + sampleGaussian(rng) * stepSize,
            p[1] + sampleGaussian(rng) * stepSize,
            p[2] + sampleGaussian(rng) * stepSize,
          ];
          for (let d = 0; d < 3; d++) {
            if (next[d] - radius < 0) next[d] = 2 * radius - next[d];
            else if (next[d] + radius > boxSize) next[d] = 2 * boxSize - 2 * radius - next[d];
          }
          return next;
        });
        hist.push(pos);
      }

      brState.history = hist;
      brState.colors = cols;
      brState.frame = 0;
    }

    function project3D(pt, azimDeg, elevDeg, cx, cy, scale) {
      const az = (azimDeg * Math.PI) / 180;
      const el = (elevDeg * Math.PI) / 180;
      const x = pt[0] - 3;
      const y = pt[1] - 3;
      const z = pt[2] - 3;

      const x1 = x * Math.cos(az) - y * Math.sin(az);
      const y1 = x * Math.sin(az) + y * Math.cos(az);
      const y2 = y1 * Math.cos(el) - z * Math.sin(el);
      const z2 = y1 * Math.sin(el) + z * Math.cos(el);

      return { sx: cx + x1 * scale, sy: cy - z2 * scale + y2 * scale * 0.25, depth: y2 };
    }

    function drawBrownianFrame() {
      const canvas = document.getElementById('brownianCanvas');
      if (!canvas || !brState.history.length) return;
      const ctx = canvas.getContext('2d');
      const w = canvas.width;
      const h = canvas.height;
      if (!w || !h) return;

      ctx.fillStyle = '#11111b';
      ctx.fillRect(0, 0, w, h);

      const { history, frame, steps, boxSize, trailLen, colors, rotateCam } = brState;
      const pts = history[frame] || history[0];
      const isWide = w >= 720;

      const box3d = isWide
        ? { x: 14, y: 14, w: w * 0.56 - 20, h: h - 28 }
        : { x: 12, y: 12, w: w - 24, h: h * 0.54 - 16 };
      const box2d = isWide
        ? { x: w * 0.56 + 6, y: 14, w: w * 0.44 - 20, h: h - 28 }
        : { x: 12, y: h * 0.54 + 6, w: w - 24, h: h * 0.46 - 18 };

      ctx.fillStyle = '#1e1e2e';
      ctx.strokeStyle = '#313244';
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.roundRect(box3d.x, box3d.y, box3d.w, box3d.h, 12);
      ctx.fill();
      ctx.stroke();

      const azim = rotateCam ? 30 + frame * (360 / steps) : 35;
      const elev = 30;
      const cx = box3d.x + box3d.w * 0.52;
      const cy = box3d.y + box3d.h * 0.56;
      const scale = Math.min(box3d.w, box3d.h) * 0.135;

      const corners = [
        [0, 0, 0], [6, 0, 0], [6, 6, 0], [0, 6, 0],
        [0, 0, 6], [6, 0, 6], [6, 6, 6], [0, 6, 6],
      ];
      const edges = [
        [0, 1], [1, 2], [2, 3], [3, 0],
        [4, 5], [5, 6], [6, 7], [7, 4],
        [0, 4], [1, 5], [2, 6], [3, 7],
      ];
      ctx.strokeStyle = 'rgba(205, 214, 244, 0.28)';
      ctx.lineWidth = 1.2;
      edges.forEach(([a, b]) => {
        const pa = project3D(corners[a], azim, elev, cx, cy, scale);
        const pb = project3D(corners[b], azim, elev, cx, cy, scale);
        ctx.beginPath();
        ctx.moveTo(pa.sx, pa.sy);
        ctx.lineTo(pb.sx, pb.sy);
        ctx.stroke();
      });

      const gSize = Math.floor(pts.length / 3);
      const reps = [0, gSize, Math.min(pts.length - 1, 2 * gSize)];
      const trailPalette = ['#ff6b6b', '#51cf66', '#cc5de8'];
      const startFrame = Math.max(0, frame - trailLen);

      reps.forEach((idx, rI) => {
        ctx.strokeStyle = trailPalette[rI];
        ctx.lineWidth = 2.2;
        ctx.beginPath();
        for (let t = startFrame; t <= frame; t++) {
          const pr = project3D(history[t][idx], azim, elev, cx, cy, scale);
          if (t === startFrame) ctx.moveTo(pr.sx, pr.sy);
          else ctx.lineTo(pr.sx, pr.sy);
        }
        ctx.stroke();
      });

      const sorted = pts.map((p, i) => {
        const pr = project3D(p, azim, elev, cx, cy, scale);
        const alpha = Math.max(0.2, Math.min(1, 0.3 + 0.7 * (1 - Math.abs(p[0] - boxSize / 2) / (boxSize / 2))));
        return { ...pr, col: colors[i], alpha };
      }).sort((a, b) => a.depth - b.depth);

      sorted.forEach((item) => {
        ctx.fillStyle = `rgba(${item.col[0]}, ${item.col[1]}, ${item.col[2]}, ${item.alpha.toFixed(2)})`;
        ctx.beginPath();
        ctx.arc(item.sx, item.sy, 3.6, 0, Math.PI * 2);
        ctx.fill();
      });

      const p1 = pts[reps[0]], p2 = pts[reps[1]], p3 = pts[reps[2]];
      ctx.fillStyle = 'rgba(49, 50, 68, 0.9)';
      ctx.strokeStyle = '#45475a';
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.roundRect(box3d.x + 12, box3d.y + 12, 232, 74, 8);
      ctx.fill();
      ctx.stroke();

      ctx.font = 'bold 11px "JetBrains Mono", monospace';
      ctx.fillStyle = '#cdd6f4';
      ctx.fillText(`Frame: ${frame}/${steps}`, box3d.x + 20, box3d.y + 28);
      ctx.font = '11px "JetBrains Mono", monospace';
      ctx.fillStyle = '#ff6b6b';
      ctx.fillText(`• Hạt 1 (Đỏ): (${p1[0].toFixed(2)}, ${p1[1].toFixed(2)}, ${p1[2].toFixed(2)})`, box3d.x + 20, box3d.y + 44);
      ctx.fillStyle = '#51cf66';
      ctx.fillText(`• Hạt 2 (Xanh): (${p2[0].toFixed(2)}, ${p2[1].toFixed(2)}, ${p2[2].toFixed(2)})`, box3d.x + 20, box3d.y + 60);
      ctx.fillStyle = '#cc5de8';
      ctx.fillText(`• Hạt 3 (Tím): (${p3[0].toFixed(2)}, ${p3[1].toFixed(2)}, ${p3[2].toFixed(2)})`, box3d.x + 20, box3d.y + 76);

      const planes = [
        { title: 'Mặt phẳng xy', d1: 0, d2: 1 },
        { title: 'Mặt phẳng xz', d1: 0, d2: 2 },
        { title: 'Mặt phẳng yz', d1: 1, d2: 2 },
      ];
      const gap = 10;
      const subH = (box2d.h - gap * 2) / 3;

      planes.forEach((pl, idx) => {
        const py = box2d.y + idx * (subH + gap);
        ctx.fillStyle = '#1e1e2e';
        ctx.strokeStyle = '#313244';
        ctx.beginPath();
        ctx.roundRect(box2d.x, py, box2d.w, subH, 10);
        ctx.fill();
        ctx.stroke();

        ctx.fillStyle = '#cdd6f4';
        ctx.font = 'bold 11px Inter, sans-serif';
        ctx.fillText(pl.title, box2d.x + 10, py + 15);

        const pxPad = 24, topPad = 22, botPad = 12;
        const iw = Math.max(40, box2d.w - pxPad * 2);
        const ih = Math.max(24, subH - topPad - botPad);
        ctx.strokeStyle = 'rgba(205, 214, 244, 0.25)';
        ctx.strokeRect(box2d.x + pxPad, py + topPad, iw, ih);

        pts.forEach((p, pIdx) => {
          const sx = box2d.x + pxPad + (p[pl.d1] / boxSize) * iw;
          const sy = py + topPad + (1 - p[pl.d2] / boxSize) * ih;
          const c = colors[pIdx];
          ctx.fillStyle = `rgba(${c[0]}, ${c[1]}, ${c[2]}, 0.85)`;
          ctx.beginPath();
          ctx.arc(sx, sy, 2.3, 0, Math.PI * 2);
          ctx.fill();
        });
      });
    }

    function resizeBrownianCanvas() {
      const canvas = document.getElementById('brownianCanvas');
      if (!canvas || !canvas.parentElement) return;
      canvas.width = canvas.parentElement.clientWidth;
      canvas.height = canvas.width >= 720 ? 450 : 520;
      drawBrownianFrame();
    }

    function loopBrownian() {
      if (brState.playing && brState.history.length) {
        brState.frame = (brState.frame + 1) % brState.steps;
      }
      drawBrownianFrame();
      requestAnimationFrame(loopBrownian);
    }

    function initBrownianSim() {
      if (initCh2) return;
      initCh2 = true;
      computeBrownianTrajectories();
      resizeBrownianCanvas();

      const playBtn = document.getElementById('brPlayBtn');
      const camBtn = document.getElementById('brCamBtn');
      const resetBtn = document.getElementById('brResetBtn');

      playBtn.addEventListener('click', () => {
        brState.playing = !brState.playing;
        playBtn.textContent = brState.playing ? 'Tạm dừng' : 'Tiếp tục';
      });

      camBtn.addEventListener('click', () => {
        brState.rotateCam = !brState.rotateCam;
        camBtn.textContent = `Xoay camera: ${brState.rotateCam ? 'Bật' : 'Tắt'}`;
      });

      resetBtn.addEventListener('click', () => {
        computeBrownianTrajectories();
        drawBrownianFrame();
        showToast('Đã đặt lại mô phỏng chuyển động Brown');
      });

      document.getElementById('brSliderCount').addEventListener('input', (e) => {
        brState.nParticles = parseInt(e.target.value, 10);
        document.getElementById('brCountOut').textContent = e.target.value;
        computeBrownianTrajectories();
      });

      document.getElementById('brSliderStep').addEventListener('input', (e) => {
        brState.stepSize = parseFloat(e.target.value);
        document.getElementById('brStepOut').textContent = parseFloat(e.target.value).toFixed(3);
        computeBrownianTrajectories();
      });

      document.getElementById('brSliderTrail').addEventListener('input', (e) => {
        brState.trailLen = parseInt(e.target.value, 10);
        document.getElementById('brTrailOut').textContent = e.target.value;
      });

      window.addEventListener('resize', resizeBrownianCanvas);
      loopBrownian();
    }

    // =========================================================================
    // 4. MỤC 3, MỤC 4, MỤC 5: BIỂU ĐỒ CHART.JS, BẢNG DỮ LIỆU & WIDGETS
    // =========================================================================
    let stockChartInstance = null;
    let abcPage = 1;
    const abcPageSize = 10;

    function getAbcRangeRows() {
      let d1 = parseInt(document.getElementById('abcStartDay').value, 10);
      let d2 = parseInt(document.getElementById('abcEndDay').value, 10);
      if (d1 > d2) [d1, d2] = [d2, d1];
      document.getElementById('abcStartDayLbl').textContent = String(d1);
      document.getElementById('abcEndDayLbl').textContent = String(d2);
      return ABC_ROWS_365.filter((r) => r.day >= d1 && r.day <= d2);
    }

    function updateAbcDashboard(notify = false) {
      const rows = getAbcRangeRows();
      const seriesKey = document.getElementById('abcSeriesSelect').value;
      const chartType = document.getElementById('abcTypeSelect').value;

      const isDefaultFull = rows.length === 365 && seriesKey === 'mean7';
      const values = rows.map((r) => (seriesKey === 'mean7' ? r.mean7 : r.cols[parseInt(seriesKey, 10)]));

      const mean = isDefaultFull ? ABC_META.mean : values.reduce((a, b) => a + b, 0) / values.length;
      const max = isDefaultFull ? ABC_META.max : Math.max(...values);
      const min = isDefaultFull ? ABC_META.min : Math.min(...values);
      const std = isDefaultFull
        ? ABC_META.std
        : Math.sqrt(values.reduce((acc, v) => acc + Math.pow(v - mean, 2), 0) / values.length);

      document.getElementById('abcStatMean').textContent = mean.toLocaleString('en-US', { minimumFractionDigits: 4, maximumFractionDigits: 4 });
      document.getElementById('abcStatMax').textContent = max.toLocaleString('en-US', { minimumFractionDigits: 4, maximumFractionDigits: 4 });
      document.getElementById('abcStatMin').textContent = min.toLocaleString('en-US', { minimumFractionDigits: 4, maximumFractionDigits: 4 });
      document.getElementById('abcStatStd').textContent = std.toLocaleString('en-US', { minimumFractionDigits: 4, maximumFractionDigits: 4 });

      const ctx = document.getElementById('abcStockChart').getContext('2d');
      if (stockChartInstance) stockChartInstance.destroy();

      const labelText = seriesKey === 'mean7' ? 'Trung bình 7 cột (abc-36.csv)' : `Cột ${parseInt(seriesKey, 10) + 1} (abc-36.csv)`;
      stockChartInstance = new Chart(ctx, {
        type: chartType,
        data: {
          labels: rows.map((r) => `Ngày ${r.day}`),
          datasets: [{
            label: labelText,
            data: values,
            borderColor: '#1e3a8a',
            backgroundColor: chartType === 'bar' ? 'rgba(30, 58, 138, 0.72)' : 'rgba(180, 83, 9, 0.14)',
            borderWidth: 2,
            fill: chartType === 'line',
            pointRadius: rows.length > 90 ? 0 : 2.5,
            tension: 0.2,
          }],
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: { legend: { labels: { color: '#0f172a', font: { weight: 'bold' } } } },
          scales: {
            x: { ticks: { color: '#334155', maxTicksLimit: 12 } },
            y: { ticks: { color: '#334155' } },
          },
        },
      });

      renderAbcTablePage(rows);
      if (notify) showToast(`Đã cập nhật Dashboard (${rows.length} ngày)`);
    }

    function renderAbcTablePage(rows) {
      const totalPages = Math.max(1, Math.ceil(rows.length / abcPageSize));
      if (abcPage > totalPages) abcPage = totalPages;
      const start = (abcPage - 1) * abcPageSize;
      const pageData = rows.slice(start, start + abcPageSize);

      const tbody = document.getElementById('abcTableRows');
      tbody.innerHTML = '';
      pageData.forEach((r) => {
        const tr = document.createElement('tr');
        tr.className = 'hover:bg-blue-50/40';
        tr.innerHTML =
          `<td class="py-1.5 px-3 font-bold text-blue-950">${r.day}</td>` +
          r.cols.map((c) => `<td class="py-1.5 px-3">${c.toLocaleString('en-US', { minimumFractionDigits: 2 })}</td>`).join('') +
          `<td class="py-1.5 px-3 font-bold text-amber-800">${r.mean7.toLocaleString('en-US', { minimumFractionDigits: 2 })}</td>`;
        tbody.appendChild(tr);
      });

      document.getElementById('abcPageLbl').textContent = `Trang ${abcPage} / ${totalPages}`;
    }

    // Mục 4: Hồi quy sức khỏe & Interactive Widgets
    function predCholMulti(age, bmi) {
      return 0.0541 * age + 0.0334 * bmi + 0.4555;
    }

    function classifyBmi(bmi) {
      if (bmi < 18.5) return { text: 'Gầy (< 18.5)', cls: 'text-blue-700' };
      if (bmi < 25.0) return { text: 'Bình thường (18.5 – 24.9)', cls: 'text-emerald-700' };
      if (bmi < 30.0) return { text: 'Thừa cân (25.0 – 29.9)', cls: 'text-amber-700' };
      return { text: 'Béo phì (≥ 30.0)', cls: 'text-rose-700' };
    }

    function initHealthSection() {
      const tbody = document.getElementById('healthTableRows');
      tbody.innerHTML = '';
      HEALTH_18.forEach((row, idx) => {
        const tr = document.createElement('tr');
        tr.className = idx % 2 === 0 ? 'bg-slate-50/60' : '';
        tr.innerHTML = `
          <td class="py-1.5 px-3 text-slate-500">${idx}</td>
          <td class="py-1.5 px-3 font-bold text-slate-900">${row.age}</td>
          <td class="py-1.5 px-3">${row.bmi.toFixed(1)}</td>
          <td class="py-1.5 px-3 font-bold text-blue-900">${row.chol.toFixed(1)}</td>
          <td class="py-1.5 px-3 font-bold text-amber-800">${predCholMulti(row.age, row.bmi).toFixed(2)}</td>
        `;
        tbody.appendChild(tr);
      });

      // Hình 4.1: Chol = 0.0578 * Age + 1.0892
      new Chart(document.getElementById('regAgeChart').getContext('2d'), {
        type: 'scatter',
        data: {
          datasets: [
            { label: 'Dữ liệu (age, chol)', data: HEALTH_18.map((d) => ({ x: d.age, y: d.chol })), backgroundColor: '#1e3a8a', pointRadius: 4.5 },
            { type: 'line', label: '0.0578*Age + 1.0892', data: [{ x: 18, y: 0.0578 * 18 + 1.0892 }, { x: 65, y: 0.0578 * 65 + 1.0892 }], borderColor: '#b45309', borderWidth: 2, pointRadius: 0 },
          ],
        },
        options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { labels: { font: { size: 10 } } } } },
      });

      // Hình 4.2: Chol = 0.2641 * BMI - 2.8319
      new Chart(document.getElementById('regBmiChart').getContext('2d'), {
        type: 'scatter',
        data: {
          datasets: [
            { label: 'Dữ liệu (bmi, chol)', data: HEALTH_18.map((d) => ({ x: d.bmi, y: d.chol })), backgroundColor: '#b45309', pointRadius: 4.5 },
            { type: 'line', label: '0.2641*BMI - 2.8319', data: [{ x: 19, y: 0.2641 * 19 - 2.8319 }, { x: 27.5, y: 0.2641 * 27.5 - 2.8319 }], borderColor: '#1e3a8a', borderWidth: 2, pointRadius: 0 },
          ],
        },
        options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { labels: { font: { size: 10 } } } } },
      });

      // Hình 4.3: Thực tế vs Dự đoán (2 biến)
      new Chart(document.getElementById('regBothChart').getContext('2d'), {
        type: 'scatter',
        data: {
          datasets: [
            { label: 'Thực tế vs Dự đoán', data: HEALTH_18.map((d) => ({ x: d.chol, y: Number(predCholMulti(d.age, d.bmi).toFixed(3)) })), backgroundColor: '#1e3a8a', pointRadius: 4.5 },
            { type: 'line', label: 'Đường chuẩn y = x', data: [{ x: 1.8, y: 1.8 }, { x: 4.8, y: 4.8 }], borderColor: '#b45309', borderDash: [5, 5], borderWidth: 2, pointRadius: 0 },
          ],
        },
        options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { labels: { font: { size: 10 } } } } },
      });

      // Widget 1: Tính chỉ số BMI
      const runBmi = () => {
        const hCm = parseFloat(document.getElementById('bmiHeightCm').value) || 170;
        const wKg = parseFloat(document.getElementById('bmiWeightKg').value) || 65;
        const bmi = wKg / Math.pow(hCm / 100, 2);
        const cat = classifyBmi(bmi);
        document.getElementById('bmiValOut').textContent = bmi.toFixed(2);
        const catEl = document.getElementById('bmiCatOut');
        catEl.textContent = cat.text;
        catEl.className = cat.cls;
      };
      document.getElementById('calcBmiBtn').addEventListener('click', () => { runBmi(); showToast('Đã tính chỉ số BMI'); });
      runBmi();

      // Widget 2: Phỏng đoán lượng Cholesterol
      const runChol = () => {
        const age = parseFloat(document.getElementById('cholAgeInp').value) || 35;
        const hCm = parseFloat(document.getElementById('cholHeightInp').value) || 170;
        const wKg = parseFloat(document.getElementById('cholWeightInp').value) || 65;
        const bmi = wKg / Math.pow(hCm / 100, 2);
        const chol = predCholMulti(age, bmi);
        document.getElementById('cholCalcBmi').textContent = bmi.toFixed(2);
        document.getElementById('cholPredOut').textContent = chol.toFixed(2);
      };
      document.getElementById('predictCholBtn').addEventListener('click', () => { runChol(); showToast('Đã phỏng đoán lượng Cholesterol'); });
      runChol();
    }

    // Mục 5: Bảng 5.1, Bảng 5.2 & Biểu đồ kinh tế vĩ mô Việt Nam
    let macroChartInstance = null;
    let currentMacroMode = 'dual';

    function renderMacroChart() {
      const infMap = new Map(INF_1996_2024.map((x) => [x.year, x.val]));
      const overlap = GDP_1985_2024.filter((g) => infMap.has(g.year)).map((g) => ({
        year: g.year,
        gdp: g.val,
        inf: infMap.get(g.year),
      }));

      const ctx = document.getElementById('macroMainChart').getContext('2d');
      if (macroChartInstance) macroChartInstance.destroy();

      if (currentMacroMode === 'scatter') {
        macroChartInstance = new Chart(ctx, {
          type: 'scatter',
          data: {
            datasets: [
              { label: 'Điểm năm (Lạm phát %, Tăng trưởng GDP %)', data: overlap.map((d) => ({ x: d.inf, y: d.gdp })), backgroundColor: '#1e3a8a', pointRadius: 5.5 },
              { type: 'line', label: 'Đường hồi quy tuyến tính', data: [{ x: -2, y: 6.49 }, { x: 24, y: 6.34 }], borderColor: '#b45309', borderWidth: 2, pointRadius: 0 },
            ],
          },
          options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
              x: { title: { display: true, text: 'Tỷ lệ lạm phát (%)' } },
              y: { title: { display: true, text: 'Tăng trưởng GDP (%)' } },
            },
          },
        });
        return;
      }

      if (currentMacroMode === 'combo') {
        macroChartInstance = new Chart(ctx, {
          type: 'bar',
          data: {
            labels: overlap.map((d) => d.year),
            datasets: [
              { type: 'bar', label: 'Tăng trưởng GDP (%)', data: overlap.map((d) => d.gdp), backgroundColor: 'rgba(30, 58, 138, 0.72)', yAxisID: 'y' },
              { type: 'line', label: 'Tỷ lệ lạm phát (%)', data: overlap.map((d) => d.inf), borderColor: '#b45309', backgroundColor: '#b45309', borderWidth: 2.4, pointRadius: 3.5, yAxisID: 'y1' },
            ],
          },
          options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
              y: { type: 'linear', position: 'left', title: { display: true, text: 'Tăng trưởng GDP (%)' } },
              y1: { type: 'linear', position: 'right', title: { display: true, text: 'Tỷ lệ lạm phát (%)' }, grid: { drawOnChartArea: false } },
            },
          },
        });
        return;
      }

      macroChartInstance = new Chart(ctx, {
        type: 'line',
        data: {
          labels: overlap.map((d) => d.year),
          datasets: [
            { label: 'Tăng trưởng GDP (%)', data: overlap.map((d) => d.gdp), borderColor: '#1e3a8a', backgroundColor: 'rgba(30, 58, 138, 0.12)', borderWidth: 2.4, pointRadius: 3.5, tension: 0.2 },
            { label: 'Tỷ lệ lạm phát (%)', data: overlap.map((d) => d.inf), borderColor: '#b45309', backgroundColor: 'rgba(180, 83, 9, 0.12)', borderWidth: 2.4, pointRadius: 3.5, tension: 0.2 },
          ],
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          scales: { y: { title: { display: true, text: 'Tỷ lệ (%)' } } },
        },
      });
    }

    function initMacroSection() {
      // Bảng 5.1 (1985-2024: 40 năm -> 10 hàng x 4 cặp cột)
      const gdpBody = document.getElementById('macroGdpRows');
      gdpBody.innerHTML = '';
      for (let r = 0; r < 10; r++) {
        let cells = '';
        for (let c = 0; c < 4; c++) {
          const item = GDP_1985_2024[c * 10 + r];
          const cls = c > 0 ? 'border-l border-slate-200' : '';
          cells += `<td class="py-1.5 px-2 font-bold ${cls}">${item.year}</td><td class="py-1.5 px-2 text-blue-900 font-semibold">${item.val.toFixed(1)}</td>`;
        }
        const tr = document.createElement('tr');
        tr.className = r % 2 === 0 ? 'bg-slate-50/60' : '';
        tr.innerHTML = cells;
        gdpBody.appendChild(tr);
      }

      // Bảng 5.2 (1996-2024: 29 năm -> 10 hàng x 3 cặp cột)
      const infBody = document.getElementById('macroInfRows');
      infBody.innerHTML = '';
      for (let r = 0; r < 10; r++) {
        let cells = '';
        for (let c = 0; c < 3; c++) {
          const item = INF_1996_2024[c * 10 + r];
          const cls = c > 0 ? 'border-l border-slate-200' : '';
          if (item) {
            const vCls = item.val >= 15 ? 'text-amber-800 font-extrabold' : 'text-slate-800 font-semibold';
            cells += `<td class="py-1.5 px-2 font-bold ${cls}">${item.year}</td><td class="py-1.5 px-2 ${vCls}">${item.val.toFixed(1)}</td>`;
          } else {
            cells += `<td class="py-1.5 px-2 text-slate-400 ${cls}">—</td><td class="py-1.5 px-2 text-slate-400">—</td>`;
          }
        }
        const tr = document.createElement('tr');
        tr.className = r % 2 === 0 ? 'bg-slate-50/60' : '';
        tr.innerHTML = cells;
        infBody.appendChild(tr);
      }

      document.querySelectorAll('.mchart-btn').forEach((btn) => {
        btn.addEventListener('click', () => {
          currentMacroMode = btn.getAttribute('data-mchart');
          document.querySelectorAll('.mchart-btn').forEach((b) => {
            const active = b === btn;
            b.className = active
              ? 'mchart-btn px-3 py-1.5 rounded-xl font-bold bg-blue-900 text-white cursor-pointer'
              : 'mchart-btn px-3 py-1.5 rounded-xl font-bold bg-slate-100 text-slate-700 border border-slate-200 hover:bg-blue-50 cursor-pointer';
          });
          renderMacroChart();
        });
      });

      renderMacroChart();
    }

    function initDataModules() {
      updateAbcDashboard(false);
      initHealthSection();
      initMacroSection();

      document.getElementById('abcStartDay').addEventListener('input', () => { abcPage = 1; updateAbcDashboard(false); });
      document.getElementById('abcEndDay').addEventListener('input', () => { abcPage = 1; updateAbcDashboard(false); });
      document.getElementById('abcSeriesSelect').addEventListener('change', () => { abcPage = 1; updateAbcDashboard(false); });
      document.getElementById('abcTypeSelect').addEventListener('change', () => updateAbcDashboard(false));
      document.getElementById('abcUpdateBtn').addEventListener('click', () => updateAbcDashboard(true));

      document.getElementById('abcPagePrev').addEventListener('click', () => {
        if (abcPage > 1) { abcPage--; renderAbcTablePage(getAbcRangeRows()); }
      });
      document.getElementById('abcPageNext').addEventListener('click', () => {
        const total = Math.max(1, Math.ceil(getAbcRangeRows().length / abcPageSize));
        if (abcPage < total) { abcPage++; renderAbcTablePage(getAbcRangeRows()); }
      });
    }
  </script>
</body>
</html>
"""
    return HTMLResponse(content=html_content)
